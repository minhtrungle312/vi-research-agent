"""Chú thích độ tin cậy cho từng nguồn được trích dẫn.

Bài toán gốc của hệ thống là **trợ lý nghiên cứu**: người dùng đọc một câu
trả lời có trích dẫn và cần biết từng trích dẫn đáng tin tới đâu. EEC/IR là
đóng góp phương pháp của luận văn, nhưng ở màn hình người dùng chúng phải
xuất hiện dưới dạng câu nói được — "ba nguồn này trùng nội dung nhau" —
chứ không phải công thức.

Module này chỉ **dịch dữ liệu đã có sang ngôn ngữ người đọc**. Không có
bước ước lượng nào: nếu một thông tin không thu được (trang không khai ngày
công bố, không lấy được toàn văn) thì hồ sơ ghi đúng là không có, không suy
đoán và không điền giá trị mặc định trông như thật.
"""

from __future__ import annotations

from ..config import DomainCategory
from ..search.loai_nguon import KHOA_MXH, NHAN_MXH, la_mang_xa_hoi
from ..models.schemas import (
    DependencyEdge,
    ExtractedEvidence,
    Source,
    SourceTrustProfile,
    SourceType,
)

KHONG_PHAN_LOAI = "chua_phan_loai"
NHAN_KHONG_PHAN_LOAI = "chưa phân loại"
NHAN_HOC_THUAT = "công bố khoa học"

_NHAN_LAY_QUA = {
    "search_api": "API tìm kiếm",
    "browser_fallback": "trình duyệt dự phòng",
}


def _nhan_lay_qua(retrieved_via: str) -> str:
    """Dịch ``Source.retrieved_via`` sang tiếng Việt.

    Giá trị dạng ``connector:<tên>`` giữ lại tên đầu nối vì đó là thông tin
    người đọc cần: bằng chứng lấy qua đầu nối học thuật có xuất xứ khác hẳn
    bằng chứng lấy qua kết quả tìm kiếm phổ thông.
    """
    if not retrieved_via:
        return "không rõ"
    # Hậu tố PDF ("browser_fallback:pdf", "connector:openalex+pdf") nói bằng
    # chứng được bóc từ file PDF chứ không từ HTML — khác biệt đáng nói vì
    # bóc PDF hay rơi mất bảng biểu.
    goc, co_pdf = retrieved_via, False
    for hau_to in (":pdf", "+pdf"):
        if goc.endswith(hau_to):
            goc, co_pdf = goc[: -len(hau_to)], True
    if goc.startswith("connector:"):
        ten = goc.split(":", 1)[1].strip() or "không rõ"
        nhan = f"đầu nối chuyên biệt ({ten})"
    else:
        nhan = _NHAN_LAY_QUA.get(goc, goc)
    return nhan + (" — bóc từ PDF" if co_pdf else "")


def _khop_domain(domain: str, muc: str) -> bool:
    """Khớp domain theo hậu tố, nhưng chỉ ở ranh giới nhãn.

    ``chinhphu.vn`` khớp ``xaydungchinhsach.chinhphu.vn`` (đúng, cùng cơ
    quan) nhưng không khớp ``khongphaichinhphu.vn`` — nếu chỉ dùng
    ``endswith`` thì một domain mạo danh sẽ được dán nhãn nguồn chính thức.
    """
    d = domain.lower().lstrip(".")
    m = muc.lower().lstrip(".")
    return bool(d) and bool(m) and (d == m or d.endswith("." + m))


def phan_loai_domain(
    domain: str | None, nhom: dict[str, DomainCategory]
) -> tuple[str, str]:
    """Trả về ``(khoá nhóm, nhãn hiển thị)`` cho một domain.

    Domain không nằm trong danh sách nào trả về "chưa phân loại" — cố ý
    không gọi là "khác": danh sách do người dùng soạn và gần như chắc chắn
    không phủ hết, nên nhãn phải nói rằng *chưa xét*, không ám chỉ đã xét và
    thấy kém tin cậy.
    """
    if not domain:
        return KHONG_PHAN_LOAI, NHAN_KHONG_PHAN_LOAI
    for khoa, muc in nhom.items():
        if any(_khop_domain(domain, d) for d in muc.domains):
            return khoa, muc.nhan
    return KHONG_PHAN_LOAI, NHAN_KHONG_PHAN_LOAI


def _ten_hien_thi(src: Source) -> str:
    """Tên gọn in cạnh số trích dẫn.

    Trước đây giao diện đọc ``Source.publisher`` — một trường không tồn tại
    trong lược đồ — nên luôn rơi xuống hostname mà không báo lỗi. Thứ tự
    đúng: tạp chí/hội nghị cho công bố khoa học, domain cho nguồn web, và
    chỉ khi thiếu cả hai mới lùi về tiêu đề hoặc URL.
    """
    if src.source_type is SourceType.SCHOLARLY and src.venue:
        return src.venue
    if src.domain:
        return src.domain
    return src.title or src.url


def lap_ho_so_nguon(
    sources: list[Source],
    evidence: list[ExtractedEvidence],
    edges: list[DependencyEdge],
    nhom_domain: dict[str, DomainCategory] | None = None,
    mien_mxh: list[str] | None = None,
) -> list[SourceTrustProfile]:
    """Lập chú thích tin cậy cho mọi nguồn.

    ``edges`` nối **bằng chứng** với nhau chứ không nối nguồn (xem
    ``dependency_graph.build_dependency_graph``), nên phải quy chiếu qua
    ``ExtractedEvidence.source_id``. Cạnh giữa hai bằng chứng của *cùng một*
    nguồn bị bỏ qua: một nguồn không thể là bản sao của chính nó, và đếm vào
    thì phần "trùng với" sẽ tự trỏ về mình.
    """
    nhom_domain = nhom_domain or {}
    nguon_theo_evidence = {e.id: e.source_id for e in evidence}

    trung: dict[str, set[str]] = {s.id: set() for s in sources}
    for c in edges:
        a = nguon_theo_evidence.get(c.source_a)
        b = nguon_theo_evidence.get(c.source_b)
        if a is None or b is None or a == b:
            continue
        if a in trung:
            trung[a].add(b)
        if b in trung:
            trung[b].add(a)

    ho_so: list[SourceTrustProfile] = []
    for s in sources:
        if s.source_type is SourceType.SCHOLARLY:
            khoa, nhan = "hoc_thuat", NHAN_HOC_THUAT
        elif la_mang_xa_hoi(s.url or s.domain, mien_mxh):
            # Quyết định của người làm luận văn (10/11/2026): mạng xã hội không
            # phải nguồn uy tín — xét TRƯỚC domain_categories để không bị một
            # nhóm khác (vd fanpage của một tờ báo) dán nhãn "báo chí".
            khoa, nhan = KHOA_MXH, NHAN_MXH
        else:
            khoa, nhan = phan_loai_domain(s.domain, nhom_domain)
        ho_so.append(
            SourceTrustProfile(
                source_id=s.id,
                url=s.url,
                ten_hien_thi=_ten_hien_thi(s),
                phan_loai=khoa,
                nhan_phan_loai=nhan,
                loai_nguon=s.source_type,
                ngay_cong_bo=s.published_at.date().isoformat()
                if s.published_at
                else None,
                lay_qua=_nhan_lay_qua(s.retrieved_via),
                co_toan_van=bool((s.raw_text or "").strip()),
                doi=s.doi,
                trung_voi_source_ids=sorted(trung.get(s.id, set())),
            )
        )
    return ho_so
