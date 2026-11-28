"""Bước 3 — Bóc tách thông tin: trích nhận định, bằng chứng và dẫn nguồn.

Mục 5.2 proposal: "hệ thống trích xuất nội dung liên quan, bằng chứng và
thông tin dẫn nguồn". Mỗi ``Source`` được đọc bởi LLM để rút ra các cặp
(nhận định, đoạn trích làm bằng chứng) gắn với truy vấn con tương ứng.

Các nhận định diễn đạt CÙNG một ý nhưng khác câu chữ (thường gặp khi nhiều
nguồn nói về cùng một sự việc) được gộp thành một ``Claim`` duy nhất bằng độ
tương đồng embedding — KHÔNG so khớp chuỗi y hệt (cách làm trước đây sẽ tách
nhầm 2 câu diễn đạt khác nhau của cùng một nhận định thành 2 Claim riêng,
khiến bước 4-5 tính EEC/IR trên bằng chứng bị rải sai, đánh giá sai độ độc
lập thực tế của tập bằng chứng).
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Optional

import numpy as np

from ..llm.base import LLMClient, LLMMessage
from ..models.schemas import (
    Claim,
    ExtractedEvidence,
    ResearchPlan,
    Source,
    SourceLanguage,
    ThongKeBocTach,
)
from ..preprocessing.embeddings import EmbeddingModel, cosine_similarity
from ..preprocessing.ngon_ngu import ngon_ngu_trich_dan
from ..preprocessing.vietnamese_text import normalize_diacritics, segment_words
from ..preprocessing.loc_phan_thua import loc_phan_thua as _loc_phan_thua
from .prompt_boc_tach import LOC_META, ham_so_khop, khop_chinh_xac, la_nhan_dinh_meta, prompt_boc_tach
from .step_budget import StepBudget

logger = logging.getLogger(__name__)

# Bản gốc, giữ để tương thích: nguồn chuẩn nay ở pipeline/prompt_boc_tach.py
# (PROMPT_GOC — nội dung y hệt). Chọn biến thể qua llm.report.prompt_boc_tach.
_EXTRACTION_SYSTEM_PROMPT = """\
Bạn đọc một tài liệu nguồn và rút ra các nhận định (claim) có liên quan đến
CÂU HỎI NGHIÊN CỨU được nêu trong phần đầu tin nhắn, kèm đoạn trích NGUYÊN
VĂN từ tài liệu làm bằng chứng cho mỗi nhận định.

Quy tắc bắt buộc:
  - "quote" PHẢI là đoạn trích nguyên văn từ tài liệu (không diễn giải lại,
    không tự bịa) — đây là yêu cầu quan trọng nhất, vì trích dẫn bịa đặt là
    rủi ro đã ghi nhận ở các hệ thống dùng LLM tổng hợp (Walters & Wilder, 2023).
  - Mức liên quan xét theo CÂU HỎI NGHIÊN CỨU GỐC, không theo việc khớp từ
    khoá của truy vấn con. Truy vấn con chỉ dùng để phân loại nhận định.
  - "sub_query_id": chọn truy vấn con khớp nhất trong danh sách. Nếu nhận
    định liên quan đến câu hỏi gốc nhưng không truy vấn con nào khớp, đặt null.
  - Nếu tài liệu không chứa thông tin nào giúp trả lời câu hỏi gốc, trả về
    danh sách "items" rỗng.

Trả lời bằng JSON:
{"items": [{"sub_query_id": "..." hoặc null, "claim": "...", "quote": "..."}, ...]}
"""

_MAX_SOURCE_CHARS_FOR_PROMPT = 12000


@dataclass
class _RawItem:
    source_id: str
    source_language: SourceLanguage
    sub_query_id: Optional[str]
    claim_text: str
    quote: str


def _sub_queries_block(plan: ResearchPlan) -> str:
    """Khối ngữ cảnh đặt trước nội dung tài liệu trong prompt bước 3.

    Câu hỏi gốc PHẢI có mặt. Truy vấn con do bước 1 sinh ra là chuỗi từ khoá
    tối ưu cho công cụ tìm kiếm ("Quy chế tuyển sinh đại học 2024 2025 …"),
    không phải tiêu chí đọc hiểu. Khi prompt chỉ đưa các chuỗi đó, model coi
    chúng là điều kiện khớp và bỏ qua tài liệu trả lời đúng câu hỏi nhưng lệch
    từ khoá. Đo trên 10 tài liệu tin tiếng Việt thật (mẫu ViFactCheck), 3 lần
    chạy mỗi phương án, ngày 19/09/2026:

      - prompt cũ: 2,3 nhận định / 1,3 tài liệu (khoảng 1-4 và 1-2);
      - có câu hỏi gốc + cho phép ``sub_query_id=null``: 9,3 nhận định /
        2,7 tài liệu (khoảng 7-11 và 2-3).

    Ba tài liệu lạc đề (du lịch, thể thao) trả rỗng ở cả hai phương án trong
    hai lần chạy có đối chiếu từng tài liệu, nên phần tăng không đến từ việc
    nới lỏng độ chính xác. Không có trích dẫn bịa nào trong 60 lượt gọi.
    """
    lines = [f"- id={sq.id}: {sq.text}" for sq in plan.sub_queries]
    return (
        f"Câu hỏi nghiên cứu gốc: {plan.original_query}\n\n"
        "Danh sách truy vấn nghiên cứu (dùng để phân loại, không phải điều "
        "kiện khớp từ khoá):\n" + "\n".join(lines)
    )


def _collect_raw_items(
    plan: ResearchPlan,
    sources: list[Source],
    llm: LLMClient,
    step_budget: Optional[StepBudget] = None,
    *,
    bien_the_prompt: str = "goc",
    so_khop: str = "chinh_xac",
    loc_phan_thua: bool = False,
) -> tuple[list[_RawItem], ThongKeBocTach]:
    he_thong = prompt_boc_tach(bien_the_prompt)
    khop = ham_so_khop(so_khop)
    so_noi_long = 0
    so_meta = 0
    loc_meta = (bien_the_prompt or "goc") in LOC_META
    valid_sub_query_ids = {sq.id for sq in plan.sub_queries}
    sub_queries_block = _sub_queries_block(plan)
    raw_items: list[_RawItem] = []
    so_json_hong = so_khong_nguyen_van = so_id_sai = so_thieu_truong = 0

    for source in sources:
        if step_budget is not None and step_budget.exhausted:
            # Dừng hợp tác khi hết ngân sách bước (Bảng 1: chặn vòng lặp làm
            # tăng chi phí) — giữ lại bằng chứng đã bóc tách được, không xử
            # lý thêm nguồn còn lại.
            break
        text = source.raw_text.strip()
        if not text:
            continue
        # 15/11/2026: bỏ trọn dòng menu/liên kết trước khi cắt cửa sổ — trích dẫn
        # vẫn được kiểm nguyên văn trên ``text`` đầy đủ bên dưới.
        cua_so = _loc_phan_thua(text) if loc_phan_thua else text
        truncated = cua_so[:_MAX_SOURCE_CHARS_FOR_PROMPT]
        user_content = (
            f"{sub_queries_block}\n\n--- Nội dung tài liệu ({source.url}) ---\n{truncated}"
        )
        try:
            payload = llm.complete_json(
                [LLMMessage(role="user", content=user_content)],
                system=he_thong,
            )
        except (ValueError, KeyError) as e:
            # LLM trả JSON không hợp lệ cho tài liệu này — bỏ qua thay vì làm
            # sập cả pipeline, nhưng PHẢI đếm được: im lặng ở đây sẽ hiện ra ở
            # Chương 4 dưới dạng "nguồn không có bằng chứng", không phân biệt
            # được với nguồn thật sự không liên quan.
            so_json_hong += 1
            logger.warning("Bỏ nguồn %s: LLM trả JSON không hợp lệ (%s)",
                           source.id, type(e).__name__)
            continue
        finally:
            if step_budget is not None:
                step_budget.consume(1)

        for item in payload.get("items", []):
            quote = (item.get("quote") or "").strip()
            claim_text = (item.get("claim") or "").strip()
            sub_query_id = item.get("sub_query_id")
            if not quote or not claim_text:
                so_thieu_truong += 1
                continue
            if loc_meta and la_nhan_dinh_meta(claim_text):
                so_meta += 1
                continue
            if sub_query_id is not None and sub_query_id not in valid_sub_query_ids:
                so_id_sai += 1
                sub_query_id = None
            # Bỏ trích dẫn không thực sự xuất hiện trong tài liệu gốc — chặn
            # sớm rủi ro trích dẫn bịa đặt ngay tại bước bóc tách.
            doan_goc = khop(quote, text)
            if doan_goc is not None and doan_goc is not quote and khop_chinh_xac(quote, text) is None:
                # Chỉ khớp nhờ nới lỏng: dùng ĐOẠN GỐC của nguồn làm trích dẫn.
                so_noi_long += 1
                quote = doan_goc
            if doan_goc is None:
                # Trích dẫn không có thật trong tài liệu: đây là tỷ lệ bịa
                # trích dẫn của model, con số đáng báo cáo trong luận văn chứ
                # không phải chi tiết cài đặt.
                so_khong_nguyen_van += 1
                continue
            raw_items.append(
                _RawItem(
                    source_id=source.id,
                    source_language=source.language,
                    sub_query_id=sub_query_id,
                    claim_text=claim_text,
                    quote=quote,
                )
            )

    if so_json_hong or so_khong_nguyen_van or so_id_sai or so_thieu_truong:
        logger.warning(
            "Bước 3 đã loại: %d nguồn JSON hỏng, %d trích dẫn không nguyên văn, "
            "%d sub_query_id không hợp lệ, %d mục thiếu claim/quote (giữ lại %d mục)",
            so_json_hong, so_khong_nguyen_van, so_id_sai, so_thieu_truong, len(raw_items),
        )
    thong_ke = ThongKeBocTach(
        so_nguon_dua_vao=len(sources),
        so_nguon_json_hong=so_json_hong,
        so_muc_thieu_truong=so_thieu_truong,
        so_muc_id_sai=so_id_sai,
        so_trich_dan_khong_nguyen_van=so_khong_nguyen_van,
        so_muc_giu_lai=len(raw_items),
        so_trich_dan_khop_noi_long=so_noi_long,
        so_nhan_dinh_meta=so_meta,
    )
    return raw_items, thong_ke


def _find_or_create_claim(
    claims: list[Claim],
    claim_embeddings: list[np.ndarray],
    claim_text: str,
    claim_embedding: np.ndarray,
    sub_query_id: Optional[str],
    similarity_threshold: float,
) -> Claim:
    """So ``claim_embedding`` với embedding đại diện của mọi Claim đã có
    (embedding của MẪU ĐẦU TIÊN được gộp vào claim đó); gộp vào Claim gần
    nhất nếu vượt ngưỡng, ngược lại tạo Claim mới.

    Đây là gộp tham lam (greedy), đơn giản và đủ dùng ở quy mô một lần chạy
    pipeline (vài chục đến vài trăm nhận định); không cần thuật toán phân
    cụm phức tạp hơn ở quy mô này.
    """
    best_index: Optional[int] = None
    best_score = -1.0
    for index, existing_embedding in enumerate(claim_embeddings):
        score = cosine_similarity(existing_embedding, claim_embedding)
        if score > best_score:
            best_index, best_score = index, score

    if best_index is not None and best_score >= similarity_threshold:
        return claims[best_index]

    new_claim = Claim(text=claim_text, sub_query_id=sub_query_id)
    claims.append(new_claim)
    claim_embeddings.append(claim_embedding)
    return new_claim


def extract_evidence(
    plan: ResearchPlan,
    sources: list[Source],
    llm: LLMClient,
    embedding_model: EmbeddingModel,
    *,
    word_segmenter: str = "underthesea",
    claim_similarity_threshold: float = 0.85,
    step_budget: Optional[StepBudget] = None,
    claims_da_co: Optional[list[Claim]] = None,
    bien_the_prompt: str = "goc",
    so_khop: str = "chinh_xac",
    loc_phan_thua: bool = False,
) -> tuple[list[Claim], list[ExtractedEvidence], ThongKeBocTach]:
    """Bóc tách nhận định + bằng chứng từ ``sources``.

    ``claims_da_co``: nhận định của các vòng TRƯỚC trong cùng lần chạy. Truyền
    vào thì phép gộp nhận định trùng ý chạy xuyên vòng — không truyền thì một
    nhận định thu lại ở vòng 2 sinh ra ``Claim`` thứ hai cùng nội dung, và
    EEC/IR tính trên hai nhận định rời nhau thay vì một.

    Trả về ``claims`` gồm **cả nhận định cũ (đã cập nhật ``evidence_ids``) và
    nhận định mới**, còn ``evidence`` **chỉ gồm bằng chứng mới** — nơi gọi gán
    lại ``state.claims`` nhưng phải nối thêm ``state.evidence``.
    """
    raw_items, thong_ke = _collect_raw_items(
        plan, sources, llm, step_budget, bien_the_prompt=bien_the_prompt, so_khop=so_khop,
        loc_phan_thua=loc_phan_thua,
    )
    if not raw_items:
        return list(claims_da_co or []), [], thong_ke

    # Nhúng theo lô một lần cho mọi claim_text để gộp nhận định trùng ý
    # (thay vì so chuỗi y hệt) — xem ``_find_or_create_claim``.
    claim_text_embeddings = embedding_model.encode([item.claim_text for item in raw_items])

    claims: list[Claim] = list(claims_da_co or [])
    claim_embeddings: list[np.ndarray] = (
        list(embedding_model.encode([c.text for c in claims])) if claims else []
    )
    evidence: list[ExtractedEvidence] = []

    for item, claim_embedding in zip(raw_items, claim_text_embeddings):
        claim = _find_or_create_claim(
            claims,
            claim_embeddings,
            item.claim_text,
            claim_embedding,
            item.sub_query_id,
            claim_similarity_threshold,
        )
        ev = ExtractedEvidence(
            source_id=item.source_id,
            claim_id=claim.id,
            quote=item.quote,
            language=ngon_ngu_trich_dan(item.quote, item.source_language),
        )
        if ev.language == SourceLanguage.VI:
            ev.segmented_tokens = segment_words(item.quote, word_segmenter)
        evidence.append(ev)
        claim.evidence_ids.append(ev.id)

    # Nhúng theo lô một lần cho mọi quote — dùng ở bước 4 (gộp bằng chứng).
    if evidence:
        vectors = embedding_model.encode([e.quote for e in evidence])
        for ev, vector in zip(evidence, vectors):
            ev.embedding = vector.tolist()

    return claims, evidence, thong_ke
