"""Vòng nghiên cứu: đo khoảng trống bằng chứng rồi sinh truy vấn tìm tiếp.

Chia rõ hai phần vì hai phần có yêu cầu khác nhau về tính tái lập:

* **Quyết định có tìm tiếp hay không** — hoàn toàn xác định, tính từ số nguồn
  phân biệt của từng truy vấn con. Không gọi mô hình. Nhờ vậy câu "vòng 2 chạy
  vì nhánh X chỉ có 1 nguồn" luôn kiểm chứng lại được từ dữ liệu lần chạy.
* **Nội dung truy vấn vòng sau** — do mô hình viết lại từ khoảng trống. Đây là
  chỗ duy nhất của vòng lặp phụ thuộc mô hình, và nó được ghi vào
  ``runs/<run_id>.llm.jsonl`` nên vẫn tra lại được.

Hai tiêu chí (``workflow_limits.tieu_chi_dung``):

* ``eec`` (MẶC ĐỊNH, đề cương §5.6): nhánh còn thiếu khi có nhận định trọng
  yếu với EEC < k. Hai trang đăng lại cùng một bài cho EEC ≈ 1 nên nhánh đó
  vẫn bị coi là thiếu — đây là điểm khác cốt lõi so với đếm nguồn.
* ``so_nguon`` (đối chứng TN4): nhánh thiếu khi có ít hơn N nguồn phân biệt.
  Tiêu chí này bị lừa bởi chính hiện tượng luận văn muốn chống: hai bản đăng
  lại đếm là hai nguồn.
"""
from __future__ import annotations

import json
from urllib.parse import urlparse

from ..llm.han_muc import HetHanMucError, la_loi_het_han_muc
from typing import Iterable, Mapping, Optional

from ..llm.base import LLMClient, LLMMessage
from ..models.schemas import (
    Claim,
    EvidenceMetrics,
    ExtractedEvidence,
    ResearchPlan,
    Source,
    SubQuery,
    SubQueryGap,
)

_HE_THONG = (
    "Bạn là trợ lý nghiên cứu. Nhiệm vụ: viết lại truy vấn tìm kiếm cho những "
    "nhánh câu hỏi còn thiếu nguồn. Chỉ trả JSON."
)


def dem_nguon_theo_nhanh(
    plan: ResearchPlan,
    claims: Iterable[Claim],
    evidence: Iterable[ExtractedEvidence],
) -> dict[str, int]:
    """Số nguồn phân biệt đang chống lưng cho từng truy vấn con."""
    nhanh_cua_claim = {c.id: c.sub_query_id for c in claims}
    nguon: dict[str, set[str]] = {sq.id: set() for sq in plan.sub_queries}
    for ev in evidence:
        nhanh = nhanh_cua_claim.get(ev.claim_id)
        if nhanh in nguon and ev.source_id:
            nguon[nhanh].add(ev.source_id)
    return {k: len(v) for k, v in nguon.items()}


def tim_nhanh_thieu(
    plan: ResearchPlan,
    claims: Iterable[Claim],
    evidence: Iterable[ExtractedEvidence],
    min_sources: int,
) -> list[SubQueryGap]:
    """Nhánh có ít hơn ``min_sources`` nguồn phân biệt, ưu tiên cao lên trước."""
    dem = dem_nguon_theo_nhanh(plan, claims, evidence)
    return [
        SubQueryGap(sub_query_id=sq.id, text=sq.text)
        for sq in sorted(plan.sub_queries, key=lambda q: (q.priority, q.text))
        if dem.get(sq.id, 0) < min_sources
    ]


def tim_nhanh_thieu_theo_eec(
    plan: ResearchPlan,
    claims: Iterable[Claim],
    evidence: Iterable[ExtractedEvidence],
    sources: Iterable[Source],
    metrics: Iterable[EvidenceMetrics],
    k: float,
    so_trong_yeu: int,
) -> tuple[list[SubQueryGap], dict[str, dict], int]:
    """Nhánh còn thiếu theo EEC: chưa có nhận định nào, hoặc có nhận định
    TRỌNG YẾU với EEC < k.

    Trọng yếu = ``so_trong_yeu`` nhận định có nhiều nguồn nhất của nhánh (hoà
    thì theo chữ, để xác định). Không đòi MỌI nhận định đạt k: một nhánh luôn
    có vài nhận định phụ chỉ một nguồn nhắc tới, đuổi theo chúng là tốn vòng
    cho thứ sẽ không vào báo cáo.

    Trả về ``(khoảng trống, chi tiết theo nhánh, số nhận định trọng yếu < k)``.
    Chi tiết gồm nhận định yếu kèm EEC và các miền đã có — đầu vào để truy
    vấn vòng sau nhắm vào nguồn ĐỘC LẬP thay vì lấy thêm bản sao.
    """
    claims = list(claims)
    theo_claim = {m.claim_id: m for m in metrics}
    mien_cua_nguon = {
        s.id: (s.domain or urlparse(s.url or "").netloc.removeprefix("www.")) for s in sources
    }
    mien_theo_nhanh: dict[str, set[str]] = {sq.id: set() for sq in plan.sub_queries}
    nhanh_cua_claim = {c.id: c.sub_query_id for c in claims}
    for ev in evidence:
        nh = nhanh_cua_claim.get(ev.claim_id)
        if nh in mien_theo_nhanh and mien_cua_nguon.get(ev.source_id):
            mien_theo_nhanh[nh].add(mien_cua_nguon[ev.source_id])

    khoang_trong: list[SubQueryGap] = []
    chi_tiet: dict[str, dict] = {}
    so_duoi_k = 0
    for sq in sorted(plan.sub_queries, key=lambda q: (q.priority, q.text)):
        cua_nhanh = [c for c in claims if c.sub_query_id == sq.id]
        cua_nhanh.sort(
            key=lambda c: (
                -(theo_claim[c.id].raw_source_count if c.id in theo_claim else 0),
                c.text,
            )
        )
        yeu = []
        for c in cua_nhanh[:so_trong_yeu]:
            m = theo_claim.get(c.id)
            eec = m.effective_evidence_count if m else 0.0
            if eec < k:
                yeu.append({"nhan_dinh": c.text[:240], "eec": round(eec, 2)})
        so_duoi_k += len(yeu)
        if not cua_nhanh or yeu:
            khoang_trong.append(SubQueryGap(sub_query_id=sq.id, text=sq.text))
            chi_tiet[sq.id] = {
                "nhan_dinh_can_nguon_doc_lap": yeu,
                "mien_da_co": sorted(mien_theo_nhanh.get(sq.id, ())),
            }
    return khoang_trong, chi_tiet, so_duoi_k



def do_phu_eec(
    plan: ResearchPlan,
    claims: Iterable[Claim],
    metrics: Iterable[EvidenceMetrics],
    k: float,
    so_trong_yeu: int,
) -> float:
    """Độ phủ EEC ∈ [0, 1]: trung bình min(EEC, k)/k trên ``so_trong_yeu`` ô
    nhận định trọng yếu của MỖI nhánh (ô trống — nhánh chưa đủ nhận định —
    tính 0). Cùng cách chọn nhận định trọng yếu với tim_nhanh_thieu_theo_eec.

    Dùng cho tiêu chí dừng eec_bao_hoa: khác "mọi nhận định đạt k" (gần như
    không bao giờ thoả trên dữ liệu thật), đại lượng này TĂNG DẦN khi một vòng
    tìm thêm được nguồn độc lập cho nhận định đã có hoặc lấp nhánh trống — và
    đứng yên khi vòng mới chỉ mang về nhận định đơn nguồn mới.
    """
    claims = list(claims)
    theo_claim = {m.claim_id: m for m in metrics}
    if not plan.sub_queries or k <= 0:
        return 0.0
    tong = 0.0
    for sq in plan.sub_queries:
        cua_nhanh = [c for c in claims if c.sub_query_id == sq.id]
        cua_nhanh.sort(
            key=lambda c: (
                -(theo_claim[c.id].raw_source_count if c.id in theo_claim else 0),
                c.text,
            )
        )
        for c in cua_nhanh[:so_trong_yeu]:
            m = theo_claim.get(c.id)
            tong += min(m.effective_evidence_count if m else 0.0, k) / k
    return tong / (len(plan.sub_queries) * so_trong_yeu)

# Hậu tố của đường dự phòng phải KHÁC bộ hậu tố lấp sàn ở bước 2
# (``số liệu``/``báo cáo``/``thống kê`` + gợi ý lĩnh vực): vòng 1 đã tiêu hết
# bộ đó để lấp cho đủ ``min_queries``, nên dùng lại thì mọi ứng viên đều
# "đã dùng" và vòng tìm tiếp chết ngay ở nhánh dự phòng.
_HAU_TO_DU_PHONG = (
    "nghiên cứu",
    "phân tích chuyên sâu",
    "công bố chính thức",
    "toàn văn",
    "số liệu mới nhất",
)


def _du_phong(gap: SubQueryGap, plan: ResearchPlan, da_dung: set[str]) -> Optional[str]:
    """Biến thể xác định khi mô hình không trả về thứ dùng được."""
    for hau_to in _HAU_TO_DU_PHONG:
        ung_vien = f"{gap.text} {hau_to}"
        if ung_vien not in da_dung:
            return ung_vien
    return None


def sinh_truy_van_tiep(
    llm: LLMClient,
    plan: ResearchPlan,
    khoang_trong: list[SubQueryGap],
    truy_van_da_dung: Iterable[str],
    *,
    claims: Iterable[Claim] = (),
    chi_tiet: Optional[Mapping[str, dict]] = None,
) -> tuple[list[SubQuery], bool]:
    """Trả về ``(truy vấn vòng sau, có dùng được output mô hình hay không)``.

    Mỗi ``SubQuery`` trả về **giữ nguyên ``id`` của nhánh còn thiếu**, chỉ đổi
    ``text``. Đây là điểm dễ sai nhất: cấp id mới thì bằng chứng thu ở vòng sau
    gắn vào một nhánh không có trong kế hoạch, độ bao phủ của nhánh cũ vĩnh
    viễn không đóng được và vòng lặp chạy tới hết trần.

    Không raise khi mô hình trả rác: vòng tìm tiếp là phần cải thiện, làm vỡ
    cả lần chạy vì nó thì đắt hơn là mất nó.
    """
    da_dung = set(truy_van_da_dung)
    if not khoang_trong:
        return [], False

    nhan_dinh_mau = [c.text for c in list(claims)[:8]]
    yeu_cau = {
        "cau_hoi_goc": plan.original_query,
        "linh_vuc": plan.domain_hint or "",
        "nhanh_con_thieu": [
            {
                "id": g.sub_query_id,
                "truy_van_cu": g.text,
                **((chi_tiet or {}).get(g.sub_query_id) or {}),
            }
            for g in khoang_trong
        ],
        "truy_van_da_dung": sorted(da_dung),
        "nhan_dinh_da_thu_duoc": nhan_dinh_mau,
    }
    if chi_tiet:
        # Đề cương §5.6: vòng sau phải tìm nguồn ĐỘC LẬP, không phải thêm bản
        # sao. Liệt kê miền đã có để mô hình né, và chỉ ra ba hướng thường cho
        # nguồn độc lập thật: nguồn sơ cấp, toà soạn khác, ngôn ngữ khác.
        huong_dan = (
            "Mỗi nhánh dưới đây có nhận định mới chỉ được một số ít nguồn "
            "ĐỘC LẬP xác nhận (eec = số nguồn độc lập hiệu dụng; các bài đăng "
            "lại của nhau chỉ tính là một). Với mỗi nhánh, viết MỘT truy vấn "
            "tìm kiếm mới, khác hẳn các truy vấn đã dùng, nhằm tìm nguồn độc "
            "lập với các miền trong 'mien_da_co'. Ưu tiên theo thứ tự: (1) "
            "nguồn SƠ CẤP — cơ quan, tổ chức, văn bản gốc công bố số liệu hoặc "
            "sự kiện đó; (2) một toà soạn hoặc tổ chức khác hẳn; (3) nguồn "
            "tiếng Anh nếu chủ đề có phạm vi quốc tế (khi đó viết truy vấn "
            "bằng tiếng Anh). "
            'Trả JSON: {"truy_van": [{"id": "<id nhánh>", "truy_van": "<câu>"}]}'
        )
    else:
        huong_dan = (
            "Với mỗi nhánh còn thiếu, viết MỘT truy vấn tìm kiếm tiếng Việt mới, "
            "khác hẳn các truy vấn đã dùng (đổi góc tiếp cận, thêm thuật ngữ "
            "chuyên ngành hoặc tên cơ quan/nguồn có thể công bố số liệu đó). "
            'Trả JSON: {"truy_van": [{"id": "<id nhánh>", "truy_van": "<câu>"}]}'
        )
    ket_qua: list[SubQuery] = []
    dung_llm = False
    try:
        payload = llm.complete_json(
            [
                LLMMessage(
                    role="user",
                    content=huong_dan + "\n\n" + json.dumps(yeu_cau, ensure_ascii=False),
                )
            ],
            system=_HE_THONG,
        )
    except Exception as exc:
        # Hết hạn mức thì KHÔNG lặng lẽ chuyển sang truy vấn dự phòng: mọi lượt
        # gọi sau (bóc tách, viết báo cáo) cũng sẽ hỏng — dừng ngay.
        if la_loi_het_han_muc(exc):
            raise HetHanMucError("viết lại truy vấn (report_llm)", exc) from exc
        payload = None

    theo_id = {g.sub_query_id: g for g in khoang_trong}
    uu_tien = {sq.id: sq.priority for sq in plan.sub_queries}
    if isinstance(payload, dict):
        for muc in payload.get("truy_van") or []:
            if not isinstance(muc, dict):
                continue
            nhanh_id = str(muc.get("id") or "")
            cau = (muc.get("truy_van") or "").strip()
            if nhanh_id not in theo_id or not cau or cau in da_dung:
                continue
            da_dung.add(cau)
            dung_llm = True
            ket_qua.append(
                SubQuery(id=nhanh_id, text=cau, priority=uu_tien.get(nhanh_id, 1))
            )

    # Nhánh nào mô hình bỏ qua thì vẫn phải được tìm tiếp: bỏ trống ở đây
    # nghĩa là nhánh đó im lặng biến khỏi vòng lặp.
    da_co = {sq.id for sq in ket_qua}
    for gap in khoang_trong:
        if gap.sub_query_id in da_co:
            continue
        cau = _du_phong(gap, plan, da_dung)
        if cau is None:
            continue
        da_dung.add(cau)
        ket_qua.append(
            SubQuery(
                id=gap.sub_query_id, text=cau, priority=uu_tien.get(gap.sub_query_id, 1)
            )
        )
    return ket_qua, dung_llm
