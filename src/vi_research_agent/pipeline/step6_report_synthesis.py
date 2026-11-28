"""Bước 6 — Tổng hợp và viết báo cáo song ngữ Việt-Anh.

Mục 5.5/6 proposal: báo cáo mặc định song ngữ, mỗi nội dung kèm trích dẫn và
liên kết nguồn, thuật ngữ học thuật nhất quán giữa hai phiên bản.

Thiết kế quan trọng: liên kết nguồn (``evidence_ids``, ``source_urls`` của
``CitedStatement``) được gán **xác định** từ dữ liệu đã có (không để LLM tự
khai id), để trích dẫn trong báo cáo luôn truy ngược được — LLM chỉ chịu
trách nhiệm viết văn bản bám sát bằng chứng được cung cấp, không tự tạo
tham chiếu nguồn.
"""
from __future__ import annotations

import logging
from collections import defaultdict
from typing import Optional

from ..llm.base import LLMClient, LLMMessage
from ..models.schemas import (
    BilingualReport,
    Claim,
    CitedStatement,
    EvidenceConflict,
    EvidenceMetrics,
    ExtractedEvidence,
    ResearchPlan,
    Source,
    SubQueryGap,
)
from ..terminology.glossary import Glossary

logger = logging.getLogger(__name__)

_REPORT_SYSTEM_PROMPT_TEMPLATE = """\
Bạn viết báo cáo nghiên cứu song ngữ Việt-Anh dựa CHỈ trên các nhận định và
bằng chứng được cung cấp — không thêm thông tin ngoài các bằng chứng đó.

Ngữ cảnh dưới đây được nhóm theo từng truy vấn con của kế hoạch nghiên cứu.

Với mỗi "claim_id", viết một đoạn 3-5 câu bằng tiếng Việt (văn phong học
thuật) và một đoạn tương đương bằng tiếng Anh (đúng nghĩa, tự nhiên). Trong
mỗi đoạn:
  - Nêu nhận định, rồi trình bày điều mà bằng chứng cho thấy: số liệu, mốc
    thời gian, tên cơ quan hoặc văn bản. Chép đúng con số và ngày tháng có
    trong trích dẫn — không làm tròn, không quy đổi, không suy ra số mới.
  - Khi nhiều bằng chứng cùng hỗ trợ, nói rõ mỗi bên thêm được thông tin gì
    thay vì nhắc lại cùng một ý.
  - Không thêm đánh giá, dự đoán hay khuyến nghị nào không nằm trong trích
    dẫn. Không có gì để nói thêm thì viết ngắn — thà 2 câu đúng còn hơn 5
    câu độn.
{conflict_block}
{glossary_block}

Cuối cùng, viết một đoạn tóm tắt tổng thể (summary_vi, summary_en) cho toàn
bộ câu hỏi nghiên cứu, dựa trên tất cả các nhận định.

Trả lời bằng JSON:
{{
  "statements": [{{"claim_id": "...", "text_vi": "...", "text_en": "..."}}, ...],
  "summary_vi": "...",
  "summary_en": "..."
}}
"""

_CONFLICT_BLOCK_TEMPLATE = """
BẤT ĐỒNG GIỮA CÁC NGUỒN đã phát hiện được (đã đối chiếu riêng, không phải
việc của bạn để phân xử lại):
{danh_sach}

Với những nhận định liên quan, đoạn văn phải nói rõ là các nguồn chưa thống
nhất và nêu cả hai phía; tóm tắt tổng thể không được viết như thể đã có kết
luận chung ở những điểm này.
"""


def _conflict_block(conflicts: list[EvidenceConflict]) -> str:
    """Đưa bất đồng vào ngữ cảnh viết bài.

    Không đưa thì báo cáo vẫn in được mục bất đồng ở cuối, nhưng phần văn
    xuôi phía trên lại khẳng định chắc nịch một phía — hai nửa của cùng một
    tài liệu nói ngược nhau, và người đọc tin nửa họ đọc trước.
    """
    if not conflicts:
        return ""
    danh_sach = "\n".join(
        f"  - ({c.loai}) {c.mo_ta} [nguồn: {c.source_url_a} vs {c.source_url_b}]"
        for c in conflicts
    )
    return _CONFLICT_BLOCK_TEMPLATE.format(danh_sach=danh_sach)


def _claims_context_block(
    plan: ResearchPlan,
    claims: list[Claim],
    evidence_by_claim: dict[str, list[ExtractedEvidence]],
    source_by_id: dict[str, Source],
) -> str:
    """Xếp ngữ cảnh theo nhánh kế hoạch thay vì một danh sách phẳng.

    Cùng bằng chứng, nhưng model thấy được nhận định nào đang trả lời câu hỏi
    con nào — nhờ đó các đoạn trong cùng một mục bổ sung cho nhau thay vì mỗi
    đoạn viết lại từ đầu. Thứ tự mục theo ``priority`` của bước 1, để bố cục
    báo cáo khớp với thứ tự ưu tiên đã lập kế hoạch.
    """
    claims_theo_nhanh: dict[str, list[Claim]] = defaultdict(list)
    for claim in claims:
        if not claim.evidence_ids:
            continue
        claims_theo_nhanh[claim.sub_query_id or ""].append(claim)

    def _khoi(tieu_de: str, nhom: list[Claim]) -> list[str]:
        dong = [f"### {tieu_de}"]
        for claim in nhom:
            dong.append(f"[claim_id={claim.id}] Nhận định: {claim.text}")
            for ev in evidence_by_claim.get(claim.id, []):
                source = source_by_id.get(ev.source_id)
                url = source.url if source else "(không rõ nguồn)"
                dong.append(f"  - Bằng chứng ({url}): {ev.quote}")
        return dong

    lines: list[str] = []
    for sq in sorted(plan.sub_queries, key=lambda q: (q.priority, q.text)):
        nhom = claims_theo_nhanh.get(sq.id)
        if nhom:
            lines += _khoi(f"Truy vấn con: {sq.text}", nhom)
    if claims_theo_nhanh.get(""):
        lines += _khoi("Trả lời thẳng câu hỏi gốc", claims_theo_nhanh[""])
    return "\n".join(lines)


def _khoang_trong(
    plan: ResearchPlan, statements: list[CitedStatement]
) -> list[SubQueryGap]:
    """Truy vấn con không có câu nào trong báo cáo.

    Tính trên ``statements`` (thứ thực sự in ra) chứ không trên ``claims``:
    một nhánh có Claim nhưng bị bước 6 bỏ sót thì với người đọc vẫn là nhánh
    không có câu trả lời, và im lặng ở đây che mất đúng cái lỗi đó.
    """
    da_tra_loi = {st.sub_query_id for st in statements if st.sub_query_id}
    return [
        SubQueryGap(sub_query_id=sq.id, text=sq.text)
        for sq in sorted(plan.sub_queries, key=lambda q: (q.priority, q.text))
        if sq.id not in da_tra_loi
    ]


def synthesize_report(
    plan: ResearchPlan,
    claims: list[Claim],
    evidence: list[ExtractedEvidence],
    metrics: list[EvidenceMetrics],
    sources: list[Source],
    llm: LLMClient,
    glossary: Glossary,
    conflicts: Optional[list[EvidenceConflict]] = None,
) -> BilingualReport:
    evidence_by_claim: dict[str, list[ExtractedEvidence]] = defaultdict(list)
    for e in evidence:
        evidence_by_claim[e.claim_id].append(e)
    source_by_id = {s.id: s for s in sources}
    claim_by_id = {c.id: c for c in claims}

    conflicts = conflicts or []
    context_block = _claims_context_block(plan, claims, evidence_by_claim, source_by_id)
    system_prompt = _REPORT_SYSTEM_PROMPT_TEMPLATE.format(
        conflict_block=_conflict_block(conflicts),
        glossary_block=glossary.as_prompt_block(context_block),
    )

    if not context_block.strip():
        # Không có Claim nào có bằng chứng — trả báo cáo rỗng thay vì gọi LLM
        # với ngữ cảnh trống (tránh LLM "bịa" nội dung không có căn cứ).
        return BilingualReport(
            query=plan.original_query,
            statements=[],
            summary_vi="Không tìm thấy bằng chứng đủ tin cậy cho câu hỏi này.",
            summary_en="No sufficiently reliable evidence was found for this query.",
            evidence_metrics=metrics,
            unanswered_sub_queries=_khoang_trong(plan, []),
            conflicts=conflicts,
        )

    payload = llm.complete_json(
        [LLMMessage(role="user", content=context_block)],
        system=system_prompt,
        # Không gắn cứng trần ở đây (trước 17/10/2026 là 8192 — mô hình suy
        # nghĩ hết trần đó và trả 0 ký tự). Trần lấy từ llm.report.max_tokens.
    )

    statements: list[CitedStatement] = []
    so_id_la = so_van_ban_rong = 0
    for item in payload.get("statements", []):
        claim_id = item.get("claim_id")
        claim = claim_by_id.get(claim_id)
        if claim is None:
            so_id_la += 1
            continue
        if not (item.get("text_vi") or "").strip() or not (item.get("text_en") or "").strip():
            # Một vế ngôn ngữ rỗng vẫn lọt vào báo cáo song ngữ thì phần thiếu
            # chỉ hiện ra khi đọc bản in — đếm để biết ngay lúc chạy.
            so_van_ban_rong += 1
        claim_evidence = evidence_by_claim.get(claim_id, [])
        source_urls = sorted(
            {
                source_by_id[e.source_id].url
                for e in claim_evidence
                if e.source_id in source_by_id
            }
        )
        statements.append(
            CitedStatement(
                # Lấy từ Claim đã đối chiếu (claim_by_id), không lấy chuỗi thô
                # LLM trả về — cùng nguyên tắc "liên kết nguồn gán xác định".
                claim_id=claim.id,
                sub_query_id=claim.sub_query_id or "",
                text_vi=item.get("text_vi", ""),
                text_en=item.get("text_en", ""),
                evidence_ids=[e.id for e in claim_evidence],
                source_urls=source_urls,
            )
        )

    claim_bo_sot = set(claim_by_id) - {st.claim_id for st in statements}
    if claim_bo_sot or so_id_la or so_van_ban_rong:
        # Claim bị LLM bỏ sót biến mất khỏi báo cáo mà không để lại dấu vết:
        # báo cáo trông hoàn chỉnh trong khi bằng chứng đã thu thập bị bỏ phí,
        # và thường là dấu hiệu chạm trần max_tokens với ngữ cảnh nhiều Claim.
        logger.warning(
            "Bước 6: %d/%d Claim không xuất hiện trong báo cáo, %d claim_id lạ, "
            "%d câu thiếu một vế ngôn ngữ",
            len(claim_bo_sot), len(claim_by_id), so_id_la, so_van_ban_rong,
        )

    full_text = " ".join(
        [s.text_vi + " " + s.text_en for s in statements]
        + [payload.get("summary_vi", ""), payload.get("summary_en", "")]
    )

    return BilingualReport(
        query=plan.original_query,
        statements=statements,
        summary_vi=payload.get("summary_vi", ""),
        summary_en=payload.get("summary_en", ""),
        evidence_metrics=metrics,
        unanswered_sub_queries=_khoang_trong(plan, statements),
        conflicts=conflicts,
        glossary_terms_used=glossary.terms_present_in(full_text),
    )
