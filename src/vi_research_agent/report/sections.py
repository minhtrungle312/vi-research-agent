"""Soạn báo cáo THEO MỤC: mỗi nhánh kế hoạch một mục, viết riêng từng mục.

Khác với bước 6 (một lượt gọi sinh cả báo cáo), lớp này gọi mô hình N+1 lần —
N mục cộng một lượt tóm tắt. Đổi lại bốn ràng buộc được cưỡng chế bằng mã,
không bằng lời dặn trong prompt:

1. **Dàn ý lấy từ kế hoạch.** Danh sách mục là ``plan.sub_queries`` theo thứ
   tự ưu tiên. Mô hình không được thêm, bớt hay đổi tên mục.
2. **Mỗi mục chỉ thấy bằng chứng của nhánh mình.** Ngữ cảnh dựng riêng cho
   từng lượt gọi. Mô hình không thể mượn số liệu của mục khác vì nó không
   nhìn thấy số liệu đó.
3. **Mọi câu mang id bằng chứng.** Câu trả về không có ``evidence_ids`` hợp
   lệ bị LOẠI ngay tại đây, trước khi tới bộ kiểm — id không tồn tại là lỗi
   của lớp soạn thảo, không phải phát hiện thú vị của lớp kiểm.
4. **Không có thông tin mới.** Lớp này không tra cứu gì, không gọi bước tìm
   kiếm. Đầu vào duy nhất là ``EvidenceBundle``.

Lớp này KHÔNG thay bước 6. Giữ cả hai để phần thực nghiệm so được "một lượt"
với "theo mục" trên cùng một bundle — đó là một trong những phép cắt bỏ rẻ
nhất có thể chạy.
"""
from __future__ import annotations

import logging
from typing import Optional, Any

from pydantic import BaseModel, Field

from ..llm.base import LLMClient, LLMMessage, PhanHoiBiCat, PhanHoiRong
from ..llm.nhat_ky import boi_canh as boi_canh_llm
from ..models.schemas import (
    NhanDinhLuoc,
    BilingualReport,
    Claim,
    CitedStatement,
    EvidenceConflict,
    ExtractedEvidence,
    Source,
    SubQuery,
    SubQueryGap,
)
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # chỉ dùng làm chú thích kiểu
    # Import thật sẽ chạy pipeline/__init__ → orchestrator → module này: vòng
    # import, vỡ khi report.sections được import TRƯỚC pipeline (vd chạy riêng
    # tests/test_report_sections.py).
    from ..pipeline.step_budget import StepBudget
from ..terminology.glossary import Glossary
from .bundle import EvidenceBundle

logger = logging.getLogger(__name__)

_SYSTEM_MUC = """\
Bạn viết MỘT MỤC của báo cáo nghiên cứu song ngữ Việt-Anh.

Mục này trả lời đúng một câu hỏi con; chỉ dùng bằng chứng được liệt kê bên
dưới, không dùng kiến thức ngoài. Nếu bằng chứng không đủ để nói điều gì thì
trả về danh sách câu rỗng — thiếu thì nói thiếu, đừng viết cho đầy.

Mỗi câu phải:
  - nêu được một ý có bằng chứng đỡ, chép đúng con số, ngày tháng, tên cơ
    quan và số hiệu văn bản như trong trích dẫn (không làm tròn, không quy
    đổi, không cộng trừ ra số mới);
  - kèm ``evidence_ids`` là id của những bằng chứng đỡ chính câu đó — chỉ các
    id có trong danh sách, không bịa id.

Không thêm đánh giá, dự đoán hay khuyến nghị không nằm trong trích dẫn.
Trong nội dung câu, KHÔNG dùng dấu ngoặc kép thẳng (") — khi cần trích từ
ngữ, dùng “ ” hoặc « ». Dấu " không escape làm hỏng JSON và mất cả mục.
{conflict_block}{glossary_block}
Trả lời bằng JSON:
{{
  "cau": [
    {{"text_vi": "...", "text_en": "...", "evidence_ids": ["..."]}}
  ]
}}
"""

_SYSTEM_TOM_TAT = """\
Bạn viết đoạn tóm tắt tổng thể cho một báo cáo nghiên cứu song ngữ.

Bạn CHỈ được nhìn thấy các câu đã viết trong các mục — tóm tắt phải là rút
gọn của chúng, không được thêm dữ kiện, con số hay kết luận nào chưa có ở
trên. Nếu các mục cho thấy nguồn chưa thống nhất ở điểm nào thì tóm tắt phải
nói là chưa thống nhất, không chọn phe.

Trả lời bằng JSON: {"summary_vi": "...", "summary_en": "..."}
"""


class MucBaoCao(BaseModel):
    """Một mục của báo cáo, tương ứng một nhánh kế hoạch."""

    sub_query_id: str
    tieu_de: str
    """Lấy nguyên văn ``SubQuery.text`` — không để mô hình đặt tên mục."""
    cau: list[CitedStatement] = Field(default_factory=list)
    so_cau_bi_loai: int = 0
    """Số câu mô hình trả về nhưng bị loại vì id bằng chứng sai hoặc thiếu."""


class BaoCaoTheoMuc(BaseModel):
    truy_van_goc: str = ""
    muc: list[MucBaoCao] = Field(default_factory=list)
    khoang_trong: list[SubQueryGap] = Field(default_factory=list)
    """Nhánh kế hoạch không có câu nào — tính trên câu THỰC SỰ in ra."""
    summary_vi: str = ""
    summary_en: str = ""
    so_luot_goi_mo_hinh: int = 0
    muc_loi: list[dict[str, str]] = Field(default_factory=list)
    """Mục mà lượt gọi mô hình hỏng (JSON hỏng, bị cắt, rỗng): ``sub_query_id``,
    ``tieu_de``, ``loi``. Mục đó vào ``khoang_trong``; các mục khác vẫn in."""
    loi_tom_tat: Optional[str] = None
    so_muc_thu_lai: int = 0
    so_nhan_dinh_bo_qua: int = 0
    """Nhận định có bằng chứng nhưng không đưa vào mục vì vượt giới hạn mỗi mục."""
    tieu_de_muc: dict[str, str] = Field(default_factory=dict)
    """sub_query_id → tiêu đề hiển thị tiếng Việt (``dat_tieu_de_muc``)."""
    so_nhan_dinh_an_chu: int = 0
    """Nhận định có số không có trong trích dẫn → chỉ đưa trích dẫn vào ngữ cảnh
    (``report.an_nhan_dinh_co_so_la``)."""
    nhan_dinh_luoc: list[NhanDinhLuoc] = Field(default_factory=list)
    """Chính các nhận định đó, kèm EEC và URL — in ở phụ lục báo cáo."""

    def tat_ca_cau(self) -> list[CitedStatement]:
        return [c for m in self.muc for c in m.cau]


def nhan_dinh_co_so_la(text: str, quotes: list[str], ngoai: list[str]) -> bool:
    """Phần chữ nhận định có con số không nằm trong trích dẫn của nó (cũng không
    nằm trong ``ngoai``: câu hỏi gốc, tiêu đề nguồn)."""
    from .verify import _cac_so, _kho_so_cua_trich_dan

    so = _cac_so(text)
    if not so:
        return False
    kho = _kho_so_cua_trich_dan(list(quotes) + list(ngoai))
    return any(not (dang & kho) for _, dang in so)


def _ngu_canh_mot_muc(
    sub_query: SubQuery,
    claims: list[Claim],
    evidence_by_claim: dict[str, list[ExtractedEvidence]],
    source_by_id: dict[str, Source],
    *,
    an_so_la: bool = False,
    cau_hoi: str = "",
    dem: Optional[dict] = None,
) -> tuple[str, set[str]]:
    """Dựng ngữ cảnh cho MỘT mục; trả kèm tập id bằng chứng được phép trích.

    Tập id trả về chính là thứ dùng để loại câu ở ràng buộc (3): mô hình chỉ
    nhìn thấy đúng các id này nên mọi id khác đều là bịa.
    """
    dong: list[str] = [f"CÂU HỎI CON: {sub_query.text}", ""]
    id_hop_le: set[str] = set()
    for claim in claims:
        ds = evidence_by_claim.get(claim.id, [])
        if not ds:
            continue
        if an_so_la and nhan_dinh_co_so_la(
            claim.text, [e.quote for e in ds],
            [cau_hoi] + [(source_by_id[e.source_id].title or "") for e in ds if e.source_id in source_by_id],
        ):
            # 10/11/2026: mô hình bóc tách hay thêm năm/ngày/số hiệu vào phần chữ
            # nhận định, rồi mô hình viết chép lại → câu lệch số. Chỉ đưa trích dẫn.
            dong.append("- Nhận định (chỉ dựa vào các trích dẫn dưới đây):")
            if dem is not None:
                dem["so_nhan_dinh_an_chu"] = dem.get("so_nhan_dinh_an_chu", 0) + 1
        else:
            dong.append(f"- Nhận định: {claim.text}")
        for e in ds:
            nguon = source_by_id.get(e.source_id)
            nhan = nguon.title or nguon.url if nguon else e.source_id
            dong.append(f'    [{e.id}] "{e.quote}" — {nhan}')
            id_hop_le.add(e.id)
        dong.append("")
    return "\n".join(dong), id_hop_le


def _khoi_bat_dong(conflicts: list[EvidenceConflict], id_hop_le: set[str],
                   evidence_by_id: Optional[dict] = None) -> str:
    """Chỉ đưa vào mục này những bất đồng có bằng chứng thuộc chính mục đó.

    Đưa hết mọi bất đồng vào mọi mục thì ràng buộc (2) mất tác dụng: mô hình
    đọc được mô tả bất đồng của nhánh khác và nhắc lại số liệu trong đó.
    """
    lien_quan = [
        c
        for c in conflicts
        if {c.evidence_id_a, c.evidence_id_b} & id_hop_le
    ]
    if not lien_quan:
        return ""
    # Một dòng mỗi nhóm chủ đề (gan_nhom_chu_de): lặp bốn mô tả cùng một chuyện
    # khiến mô hình viết bốn câu "các nguồn chưa thống nhất" giống nhau.
    da_co: set = set()
    dong_bd: list[str] = []
    for c in lien_quan:
        k = getattr(c, "nhom", None) or c.id
        if k in da_co:
            continue
        da_co.add(k)
        dong_bd.append(f"  - ({c.loai}) {c.mo_ta}")
        if evidence_by_id is not None:
            # 14/11/2026 (bat_dong_trich_hai_ben = day_du): đưa id + trích dẫn của
            # CẢ HAI bên để câu thuật lại bất đồng trích được bên kia.
            for eid in (c.evidence_id_a, c.evidence_id_b):
                e = evidence_by_id.get(eid)
                if e is not None:
                    dong_bd.append(f'      [{e.id}] "{e.quote}"')
    danh_sach = "\n".join(dong_bd)
    if evidence_by_id is not None:
        return (
            "\nCác nguồn CHƯA THỐNG NHẤT ở những điểm sau (đã đối chiếu riêng, "
            "không phải việc của bạn phân xử lại):\n"
            f"{danh_sach}\n"
            "Câu nào chạm tới các điểm này phải nêu cả hai phía VÀ ghi trong evidence_ids "
            "id bằng chứng của CẢ HAI phía (các id ở ngay trên).\n"
        )
    return (
        "\nCác nguồn CHƯA THỐNG NHẤT ở những điểm sau (đã đối chiếu riêng, "
        "không phải việc của bạn phân xử lại):\n"
        f"{danh_sach}\n"
        "Câu nào chạm tới các điểm này phải nêu cả hai phía.\n"
    )


def _id_ben_kia(conflicts: list[EvidenceConflict], id_hop_le: set[str], che_do: str) -> set[str]:
    """Chế độ ``day_du``: id bằng chứng của bên kia trong các bất đồng của mục
    cũng được phép trích (chúng đã được in trong khối bất đồng)."""
    if che_do != "day_du":
        return set()
    return {e for c in conflicts if {c.evidence_id_a, c.evidence_id_b} & id_hop_le for e in (c.evidence_id_a, c.evidence_id_b)}


def _cau_hop_le(
    muc_tra_ve: object,
    id_hop_le: set[str],
    evidence_by_id: dict[str, ExtractedEvidence],
    source_by_id: dict[str, Source],
    claim_of_evidence: dict[str, str],
) -> Optional[CitedStatement]:
    if not isinstance(muc_tra_ve, dict):
        return None
    text_vi = (muc_tra_ve.get("text_vi") or "").strip()
    text_en = (muc_tra_ve.get("text_en") or "").strip()
    ids_tho = muc_tra_ve.get("evidence_ids") or []
    if not text_vi or not isinstance(ids_tho, list):
        return None
    ids = [str(i) for i in ids_tho if str(i) in id_hop_le]
    if not ids:
        return None
    urls: list[str] = []
    for eid in ids:
        e = evidence_by_id.get(eid)
        nguon = source_by_id.get(e.source_id) if e else None
        if nguon and nguon.url and nguon.url not in urls:
            urls.append(nguon.url)
    # claim_id gán XÁC ĐỊNH từ bằng chứng đầu tiên, không lấy chuỗi mô hình
    # trả về — cùng lý do như ở bước 6.
    return CitedStatement(
        claim_id=claim_of_evidence.get(ids[0], ""),
        text_vi=text_vi,
        text_en=text_en,
        evidence_ids=ids,
        source_urls=urls,
    )




def chon_nhan_dinh_cho_muc(
    claims: list[Claim],
    metrics_by_claim: dict[str, EvidenceMetrics],
    evidence_by_claim: dict[str, list[ExtractedEvidence]],
    toi_da: Optional[int],
) -> list[Claim]:
    """Chọn tối đa ``toi_da`` nhận định cho một mục, giữ thứ tự ban đầu.

    Vì sao (17/10/2026): báo cáo đủ mọi nhận định dài ~16.600 từ, 121 câu —
    không ai đọc hết, và các nhận định mạnh nhất chìm giữa các nhận định một
    nguồn. Xếp hạng XÁC ĐỊNH, không nhờ mô hình chọn: EEC (số nguồn độc lập)
    → số nguồn thô → số bằng chứng → thứ tự đến (nguồn đã được chọn đọc theo
    độ liên quan, nên thứ tự đến là một tín hiệu liên quan). Nhận định không
    được chọn KHÔNG mất: vẫn nằm trong state, EEC/IR, log lần chạy, và được
    đếm ở mục "Độ tin cậy tổng thể".
    """
    co_bang_chung = [c for c in claims if evidence_by_claim.get(c.id)]
    if toi_da is None or len(co_bang_chung) <= toi_da:
        return co_bang_chung
    thu_tu = {c.id: i for i, c in enumerate(co_bang_chung)}

    def khoa(c: Claim):
        m = metrics_by_claim.get(c.id)
        return (
            -(m.effective_evidence_count if m else 0.0),
            -(m.raw_source_count if m else 0),
            -len(evidence_by_claim.get(c.id, [])),
            thu_tu[c.id],
        )

    chon = {c.id for c in sorted(co_bang_chung, key=khoa)[:toi_da]}
    return [c for c in co_bang_chung if c.id in chon]

TIEU_DE_NGOAI_NHANH = "Thông tin liên quan khác"

_NHAC_THU_LAI = (
    "\n\nLẦN TRƯỚC phản hồi không parse được thành JSON hợp lệ. Trả lại đúng "
    "định dạng JSON đã yêu cầu; trong nội dung câu tuyệt đối không dùng dấu "
    "ngoặc kép thẳng (\") — dùng “ ” hoặc « »."
)


def _goi_mot_muc(
    llm: LLMClient,
    ngu_canh: str,
    system: str,
    sub_query_id: str,
    ket_qua: "BaoCaoTheoMuc",
) -> Any:
    """Một lượt soạn mục, THỬ LẠI MỘT LẦN nếu JSON hỏng.

    Lần chạy 17/10/2026 mất nhánh 22 nhận định vì mô hình để một dấu ``"``
    không escape (``chuỗi cung ứng "xanh"``) — lỗi ngẫu nhiên, lượt thứ hai
    gần như chắc chắn qua, và một lượt mục chỉ tốn vài xu. KHÔNG thử lại khi
    phản hồi bị cắt hoặc rỗng: nội dung quá dài thì lượt sau cũng dài như thế,
    còn phản hồi rỗng đã được client tự thử lại.
    """
    for lan in (1, 2):
        try:
            with boi_canh_llm(sub_query_id=sub_query_id):
                payload = llm.complete_json(
                    [LLMMessage(role="user", content=ngu_canh)],
                    system=system if lan == 1 else system + _NHAC_THU_LAI,
                )
        except ValueError as exc:
            ket_qua.so_luot_goi_mo_hinh += 1
            if lan == 2 or isinstance(exc, (PhanHoiBiCat, PhanHoiRong)):
                raise
            logger.warning("Mục %s: JSON hỏng (%s) — thử lại một lần", sub_query_id, exc)
            ket_qua.so_muc_thu_lai += 1
            continue
        ket_qua.so_luot_goi_mo_hinh += 1
        return payload

_HE_THONG_TIEU_DE = (
    "Bạn đặt tiêu đề mục cho một báo cáo nghiên cứu tiếng Việt. Mỗi mục ứng với một "
    "truy vấn tìm kiếm (có thể bằng tiếng Anh, có thể dài). Viết lại MỖI truy vấn thành "
    "một tiêu đề tiếng Việt ngắn (≤ 12 từ), dạng cụm danh từ, giữ nguyên tên riêng, số "
    "hiệu văn bản và thuật ngữ. CHỈ diễn đạt lại nội dung của truy vấn: không thêm số "
    "liệu, mốc thời gian, tên cơ quan hay kết luận nào không có trong truy vấn. Trả JSON: "
    '{"tieu_de": [{"id": "<id>", "tieu_de": "<tiêu đề>"}]}'
)


def dat_tieu_de_muc(plan, llm: LLMClient) -> dict[str, str]:
    """Tiêu đề hiển thị tiếng Việt cho từng nhánh kế hoạch (11/11/2026, L7).

    Trước đây tiêu đề mục là NGUYÊN VĂN truy vấn tìm kiếm — có câu tiếng Anh,
    có câu dài như một truy vấn Google. Vẫn giữ nguyên tắc cũ "mô hình không
    đặt tên mục từ bằng chứng": lượt gọi này chỉ thấy câu hỏi gốc và các truy
    vấn, KHÔNG thấy bằng chứng; tiêu đề nào mang con số không có trong truy vấn
    hay câu hỏi gốc thì bỏ, dùng lại nguyên văn. Lỗi → {} (nơi dùng tự quay về
    ``SubQuery.text``).
    """
    from .verify import _cac_so, _kho_so_cua_trich_dan

    if plan is None or not plan.sub_queries:
        return {}
    yeu_cau = "CÂU HỎI GỐC: " + (plan.original_query or "") + "\n\nTRUY VẤN:\n" + "\n".join(
        f"- id={sq.id}: {sq.text}" for sq in plan.sub_queries
    )
    goc = {sq.id: sq.text for sq in plan.sub_queries}
    # Thử tối đa hai lần: GD-01 (phat_lai50) nhận phản hồi RỖNG ở lần duy nhất
    # và rơi về nguyên văn truy vấn. Hết hạn mức thì ném lên như mọi lượt gọi.
    payload = None
    for lan in range(2):
        try:
            payload = llm.complete_json([LLMMessage(role="user", content=yeu_cau)], system=_HE_THONG_TIEU_DE, max_tokens=2048)
        except Exception as exc:  # noqa: BLE001 — tiêu đề là phần phụ
            from ..llm.han_muc import la_loi_het_han_muc

            if la_loi_het_han_muc(exc):
                raise
            logger.warning("Không đặt được tiêu đề mục lần %d (%s)", lan + 1, type(exc).__name__)
            payload = None
        if any(isinstance(it, dict) and str(it.get("id") or "") in goc
               for it in ((payload or {}).get("tieu_de") or [])):
            break
    ra: dict[str, str] = {}
    for it in (payload or {}).get("tieu_de", []) or []:
        if not isinstance(it, dict):
            continue
        sid, td = str(it.get("id") or ""), " ".join(str(it.get("tieu_de") or "").split())
        if sid not in goc or not td or len(td) > 120:
            continue
        kho = _kho_so_cua_trich_dan([goc[sid], plan.original_query or ""])
        if any(not (dang & kho) for _, dang in _cac_so(td)):
            continue  # tiêu đề mang số không có trong truy vấn → không dùng
        ra[sid] = td.rstrip(".")
    return ra


def soan_theo_muc(
    bundle: EvidenceBundle,
    llm: LLMClient,
    glossary: Optional[Glossary] = None,
    *,
    step_budget: Optional[StepBudget] = None,
    max_nhan_dinh_moi_muc: Optional[int] = None,
    an_nhan_dinh_co_so_la: bool = False,
    dat_tieu_de: bool = False,
    bat_dong_trich_hai_ben: str = "tat",
) -> BaoCaoTheoMuc:
    """Soạn báo cáo theo mục từ bundle. Không gọi tìm kiếm, không tra cứu.

    ``max_nhan_dinh_moi_muc``: chỉ đưa vào mỗi mục tối đa ngần ấy nhận định
    (xem ``chon_nhan_dinh_cho_muc``). None = không giới hạn.
    """
    ket_qua = BaoCaoTheoMuc(truy_van_goc=bundle.truy_van_goc)
    plan = bundle.plan
    if plan is None:
        return ket_qua

    evidence_by_claim = bundle.bang_chung_theo_nhan_dinh()
    evidence_by_id = bundle.bang_chung_theo_id()
    source_by_id = bundle.nguon_theo_id()
    claim_of_evidence = {e.id: e.claim_id for e in bundle.evidence}
    _dem_an: dict = {}
    _tuy_chon_an = dict(an_so_la=an_nhan_dinh_co_so_la, cau_hoi=bundle.truy_van_goc or "", dem=_dem_an)
    claims_by_sub_query: dict[str, list[Claim]] = {}
    for c in bundle.claims:
        claims_by_sub_query.setdefault(c.sub_query_id or "", []).append(c)

    def khoi_thuat_ngu(ngu_canh: str) -> str:
        # Theo TỪNG mục: bảng lõi + thuật ngữ lĩnh vực có trong bằng chứng của
        # mục đó (terminology/glossary.py) — không chèn cả nghìn dòng.
        b = glossary.as_prompt_block(ngu_canh) if glossary else ""
        return f"\n{b}\n" if b else ""
    metrics_by_claim = {m.claim_id: m for m in bundle.metrics}

    def _gioi_han(cs: list[Claim], tieu_de: str) -> list[Claim]:
        chon = chon_nhan_dinh_cho_muc(cs, metrics_by_claim, evidence_by_claim, max_nhan_dinh_moi_muc)
        ket_qua.so_nhan_dinh_bo_qua += sum(1 for c in cs if evidence_by_claim.get(c.id)) - len(chon)
        da_chon = {c.id for c in chon}
        for c in cs:
            ev = evidence_by_claim.get(c.id) or []
            if not ev or c.id in da_chon:
                continue
            m = metrics_by_claim.get(c.id)
            urls = list(dict.fromkeys(
                s.url for e in ev if (s := source_by_id.get(e.source_id)) is not None and s.url
            ))
            ket_qua.nhan_dinh_luoc.append(
                NhanDinhLuoc(
                    claim_id=c.id,
                    text=c.text,
                    sub_query_id=c.sub_query_id,
                    tieu_de_muc=tieu_de,
                    eec=m.effective_evidence_count if m else None,
                    so_nguon=len(urls),
                    urls=urls,
                )
            )
        return chon

    for sub_query in sorted(plan.sub_queries, key=lambda sq: sq.priority):
        claims = _gioi_han(claims_by_sub_query.get(sub_query.id, []), sub_query.text)
        ngu_canh, id_hop_le = _ngu_canh_mot_muc(
            sub_query, claims, evidence_by_claim, source_by_id, **_tuy_chon_an
        )
        if not id_hop_le:
            # Không có bằng chứng thì không gọi mô hình: một lượt gọi với ngữ
            # cảnh rỗng chỉ có thể sinh ra văn không nguồn.
            ket_qua.khoang_trong.append(
                SubQueryGap(sub_query_id=sub_query.id, text=sub_query.text)
            )
            continue

        system = _SYSTEM_MUC.format(
            conflict_block=_khoi_bat_dong(bundle.conflicts, id_hop_le, evidence_by_id if bat_dong_trich_hai_ben == "day_du" else None),
            glossary_block=khoi_thuat_ngu(ngu_canh),
        )
        if step_budget is not None:
            step_budget.consume(1)
        # Gắn nhánh kế hoạch vào nhật ký gọi mô hình: một mục báo cáo sai
        # thì phải truy được đúng lượt gọi đã sinh ra nó.
        try:
            payload = _goi_mot_muc(llm, ngu_canh, system, sub_query.id, ket_qua)
        except ValueError as exc:
            # Lỗi NỘI DUNG của riêng mục này (JSON hỏng, phản hồi bị cắt hoặc
            # rỗng — đều là ValueError): một mục hỏng không được kéo cả báo cáo
            # và các mục đã viết xong theo. Lượt gọi đã nằm trong nhật ký gọi
            # mô hình. Lỗi API/mạng/khoá KHÔNG bắt ở đây: chúng hỏng mọi mục
            # như nhau, nuốt đi chỉ ra một báo cáo rỗng trông như hợp lệ.
            loi = f"{type(exc).__name__}: {exc}"[:500]
            logger.warning("Mục %r: lượt gọi mô hình hỏng, bỏ qua mục (%s)", sub_query.text, loi)
            ket_qua.muc_loi.append(
                {"sub_query_id": sub_query.id, "tieu_de": sub_query.text, "loi": loi}
            )
            ket_qua.khoang_trong.append(
                SubQueryGap(
                    sub_query_id=sub_query.id,
                    text=sub_query.text,
                    ly_do="loi_soan",
                    so_nhan_dinh=len(claims),
                )
            )
            continue

        tho = payload.get("cau") if isinstance(payload, dict) else None
        tho = tho if isinstance(tho, list) else []
        cau: list[CitedStatement] = []
        bi_loai = 0
        for muc_tra_ve in tho:
            st = _cau_hop_le(
                muc_tra_ve,
                id_hop_le | _id_ben_kia(bundle.conflicts, id_hop_le, bat_dong_trich_hai_ben),
                evidence_by_id,
                source_by_id,
                claim_of_evidence,
            )
            if st is None:
                bi_loai += 1
                continue
            st.sub_query_id = sub_query.id
            cau.append(st)
        if bi_loai:
            logger.warning(
                "Mục %r: loại %d/%d câu vì thiếu hoặc sai id bằng chứng",
                sub_query.text,
                bi_loai,
                len(tho),
            )
        if not cau:
            ket_qua.khoang_trong.append(
                SubQueryGap(
                    sub_query_id=sub_query.id,
                    text=sub_query.text,
                    # Mô hình trả câu nhưng câu nào cũng sai id: lỗi soạn, không
                    # phải "không có bằng chứng". Trả danh sách rỗng thì đúng
                    # là mô hình thấy bằng chứng không đủ để nói gì.
                    ly_do="cau_bi_loai" if bi_loai else "khong_co_bang_chung",
                    so_nhan_dinh=len(claims),
                )
            )
            continue
        ket_qua.muc.append(
            MucBaoCao(
                sub_query_id=sub_query.id,
                tieu_de=sub_query.text,
                cau=cau,
                so_cau_bi_loai=bi_loai,
            )
        )

    # Nhận định mô hình bóc tách không gắn được vào nhánh nào (sub_query_id
    # rỗng) — 4–7 nhận định mỗi lần chạy thật 17/10/2026 — trước đây rơi khỏi
    # báo cáo theo mục. Soạn thành một mục cuối, ngữ cảnh là câu hỏi gốc. Câu
    # mang sub_query_id="": bộ xuất bản đã gom nhóm đó thành một mục riêng.
    khong_nhanh = _gioi_han(claims_by_sub_query.get("", []), TIEU_DE_NGOAI_NHANH)
    if khong_nhanh:
        gia = SubQuery(id="_khong_nhanh", text=bundle.truy_van_goc or "câu hỏi gốc", priority=99)
        ngu_canh, id_hop_le = _ngu_canh_mot_muc(
            gia, khong_nhanh, evidence_by_claim, source_by_id, **_tuy_chon_an)
        if id_hop_le:
            system = _SYSTEM_MUC.format(
                conflict_block=_khoi_bat_dong(bundle.conflicts, id_hop_le, evidence_by_id if bat_dong_trich_hai_ben == "day_du" else None),
                glossary_block=khoi_thuat_ngu(ngu_canh),
            )
            try:
                payload = _goi_mot_muc(llm, ngu_canh, system, gia.id, ket_qua)
            except ValueError as exc:
                logger.warning("Mục nhận định ngoài nhánh hỏng, bỏ qua (%s)", exc)
                ket_qua.muc_loi.append(
                    {"sub_query_id": gia.id, "tieu_de": TIEU_DE_NGOAI_NHANH, "loi": f"{type(exc).__name__}: {exc}"[:500]}
                )
                payload = None
            tho = payload.get("cau") if isinstance(payload, dict) else None
            cau = []
            for muc_tra_ve in tho if isinstance(tho, list) else []:
                st = _cau_hop_le(muc_tra_ve, id_hop_le | _id_ben_kia(bundle.conflicts, id_hop_le, bat_dong_trich_hai_ben), evidence_by_id, source_by_id, claim_of_evidence)
                if st is not None:
                    st.sub_query_id = ""  # quy ước repo: rỗng = ngoài nhánh (KHÔNG None)
                    cau.append(st)
            if cau:
                ket_qua.muc.append(MucBaoCao(sub_query_id="", tieu_de=TIEU_DE_NGOAI_NHANH, cau=cau))

    if ket_qua.muc:
        _tom_tat(ket_qua, llm, step_budget)
    else:
        # Cùng câu chữ với single_pass (step6) khi không có bằng chứng: hai
        # chế độ phải nói giống nhau về cùng một tình trạng, không thì người
        # đọc thấy một báo cáo trống trơn và tưởng lỗi hiển thị.
        ket_qua.summary_vi = "Không tìm thấy bằng chứng đủ tin cậy cho câu hỏi này."
        ket_qua.summary_en = "No sufficiently reliable evidence was found for this query."
    ket_qua.so_nhan_dinh_an_chu = _dem_an.get("so_nhan_dinh_an_chu", 0)
    if dat_tieu_de:
        ket_qua.tieu_de_muc = dat_tieu_de_muc(plan, llm)
        if ket_qua.tieu_de_muc:
            ket_qua.so_luot_goi_mo_hinh += 1
    return ket_qua


def _tom_tat(
    ket_qua: BaoCaoTheoMuc, llm: LLMClient, step_budget: Optional[StepBudget]
) -> None:
    """Lượt +1: tóm tắt CHỈ nhìn thấy các câu đã viết, không thấy bằng chứng.

    Cố ý cắt bằng chứng khỏi ngữ cảnh: tóm tắt mà đọc lại được trích dẫn thô
    thì nó có thể đưa vào kết luận một con số chưa mục nào dám khẳng định.
    """
    than = "\n\n".join(
        f"MỤC: {m.tieu_de}\n" + "\n".join(f"- {c.text_vi}" for c in m.cau)
        for m in ket_qua.muc
    )
    if step_budget is not None:
        step_budget.consume(1)
    try:
        try:
            payload = llm.complete_json(
                [LLMMessage(role="user", content=than)], system=_SYSTEM_TOM_TAT
            )
        except ValueError:
            # Thử lại MỘT lần (08/11/2026, PL-08: JSON tóm tắt có ngoặc kép
            # không escape). Lần hai hỏng nữa mới bỏ tóm tắt.
            ket_qua.so_luot_goi_mo_hinh += 1
            payload = llm.complete_json(
                [LLMMessage(role="user", content=than)],
                system=_SYSTEM_TOM_TAT
                + "\nTrong giá trị chuỗi JSON, KHÔNG dùng dấu ngoặc kép \" (dùng « » nếu cần trích).",
            )
    except ValueError as exc:
        # Các mục đã viết xong là phần có giá trị; mất tóm tắt thì báo cáo
        # vẫn đọc được, mất cả báo cáo thì không.
        ket_qua.so_luot_goi_mo_hinh += 1
        ket_qua.loi_tom_tat = f"{type(exc).__name__}: {exc}"[:500]
        logger.warning("Lượt tóm tắt hỏng, báo cáo không có tóm tắt (%s)", ket_qua.loi_tom_tat)
        ket_qua.summary_vi = "(Không tạo được đoạn tóm tắt — xem các mục bên dưới.)"
        ket_qua.summary_en = "(Summary could not be generated — see the sections below.)"
        return
    ket_qua.so_luot_goi_mo_hinh += 1
    if isinstance(payload, dict):
        ket_qua.summary_vi = (payload.get("summary_vi") or "").strip()
        ket_qua.summary_en = (payload.get("summary_en") or "").strip()


def sang_bao_cao_song_ngu(
    bao_cao: BaoCaoTheoMuc, bundle: EvidenceBundle
) -> BilingualReport:
    """Đưa báo cáo theo mục về ``BilingualReport`` để dùng lại bộ xuất bản.

    Không mất thông tin mục: ``CitedStatement.sub_query_id`` đã mang nhánh kế
    hoạch, và ``export/markdown.py`` đã nhóm theo nhánh khi được truyền
    ``plan``. Nhờ vậy lớp mới không phải dựng một bộ kết xuất song song —
    thứ chắc chắn sẽ lệch khỏi bộ cũ sau vài lần sửa.
    """
    return BilingualReport(
        query=bao_cao.truy_van_goc or bundle.truy_van_goc,
        statements=bao_cao.tat_ca_cau(),
        summary_vi=bao_cao.summary_vi,
        summary_en=bao_cao.summary_en,
        evidence_metrics=bundle.metrics,
        unanswered_sub_queries=bao_cao.khoang_trong,
        conflicts=bundle.conflicts,
        nhan_dinh_luoc=bao_cao.nhan_dinh_luoc,
        tieu_de_muc=bao_cao.tieu_de_muc,
    )
