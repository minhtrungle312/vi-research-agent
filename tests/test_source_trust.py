"""Test cho chú thích tin cậy theo từng nguồn.

Phần này là thứ người dùng gặp trực tiếp dưới mỗi trích dẫn, nên chỗ dễ sai
nhất không phải tính toán mà là **nói quá**: dán nhãn "nguồn chính thức" cho
một domain mạo danh, hay im lặng khi chỉ có đoạn trích. Hai loại đó được pin
ở đây.
"""

from __future__ import annotations

from datetime import datetime, timezone

from vi_research_agent.config import DomainCategory
from vi_research_agent.evidence.source_trust import (
    NHAN_HOC_THUAT,
    NHAN_KHONG_PHAN_LOAI,
    lap_ho_so_nguon,
)
from vi_research_agent.models.schemas import (
    DependencyEdge,
    DependencySignal,
    ExtractedEvidence,
    Source,
    SourceLanguage,
    SourceType,
)

NHOM = {
    "chinh_thuc": DomainCategory(nhan="nguồn chính thức", domains=["chinhphu.vn"]),
    "bao_chi": DomainCategory(nhan="báo chí", domains=["vnexpress.net"]),
}


def _nguon(url: str, **kw) -> Source:
    kw.setdefault("language", SourceLanguage.VI)
    kw.setdefault("retrieved_via", "search_api")
    return Source(url=url, title=kw.pop("title", "T"), **kw)


def _bc(id_: str, source_id: str) -> ExtractedEvidence:
    return ExtractedEvidence(
        id=id_, source_id=source_id, claim_id="c1", quote="q", language=SourceLanguage.VI
    )


def test_domain_con_thuoc_cung_nhom_domain_cha() -> None:
    s = _nguon("https://xaydungchinhsach.chinhphu.vn/a")
    (h,) = lap_ho_so_nguon([s], [], [], NHOM)

    assert h.nhan_phan_loai == "nguồn chính thức"


def test_domain_mao_danh_khong_duoc_nhan_nhan_chinh_thuc() -> None:
    """Khớp hậu tố trần sẽ dán nhãn nguồn chính thức cho domain mạo danh —
    đúng loại sai mà một trợ lý nghiên cứu không được phép mắc."""
    s = _nguon("https://khongphaichinhphu.vn/a")
    (h,) = lap_ho_so_nguon([s], [], [], NHOM)

    assert h.nhan_phan_loai == NHAN_KHONG_PHAN_LOAI


def test_domain_ngoai_danh_sach_la_chua_phan_loai_chu_khong_phai_khac() -> None:
    s = _nguon("https://blog-nao-do.com/a")
    (h,) = lap_ho_so_nguon([s], [], [], NHOM)

    assert h.phan_loai == "chua_phan_loai"
    assert "chưa" in h.nhan_phan_loai


def test_nguon_hoc_thuat_lay_ten_tap_chi_va_nhan_rieng() -> None:
    s = _nguon(
        "https://doi.org/10.1/x",
        source_type=SourceType.SCHOLARLY,
        venue="Journal of Testing",
        doi="10.1/x",
    )
    (h,) = lap_ho_so_nguon([s], [], [], NHOM)

    assert h.nhan_phan_loai == NHAN_HOC_THUAT
    assert h.ten_hien_thi == "Journal of Testing"
    assert h.doi == "10.1/x"


def test_thieu_toan_van_va_thieu_ngay_phai_lo_ra() -> None:
    """Không có thì nói là không có — không điền giá trị trông như thật."""
    s = _nguon("https://vnexpress.net/a", raw_text="   ")
    (h,) = lap_ho_so_nguon([s], [], [], NHOM)

    assert h.co_toan_van is False
    assert h.ngay_cong_bo is None


def test_co_toan_van_va_ngay_dung_dinh_dang_iso() -> None:
    s = _nguon(
        "https://vnexpress.net/a",
        raw_text="nội dung đầy đủ",
        published_at=datetime(2025, 4, 6, 13, 30, tzinfo=timezone.utc),
    )
    (h,) = lap_ho_so_nguon([s], [], [], NHOM)

    assert h.co_toan_van is True
    assert h.ngay_cong_bo == "2025-04-06"


def test_trung_noi_dung_quy_chieu_qua_bang_chung() -> None:
    """Cạnh phụ thuộc nối bằng chứng với bằng chứng; hồ sơ phải dịch sang
    quan hệ giữa NGUỒN, nếu không phần "trùng với" sẽ luôn rỗng."""
    a, b = _nguon("https://vnexpress.net/a"), _nguon("https://tuoitre.vn/b")
    ev = [_bc("e1", a.id), _bc("e2", b.id)]
    canh = [
        DependencyEdge(
            source_a="e1",
            source_b="e2",
            signal=DependencySignal.REPUBLISH_OR_SYNDICATION,
            weight=0.9,
        )
    ]

    ha, hb = lap_ho_so_nguon([a, b], ev, canh, NHOM)

    assert ha.trung_voi_source_ids == [b.id]
    assert hb.trung_voi_source_ids == [a.id]


def test_hai_bang_chung_cung_mot_nguon_khong_tu_tro_ve_minh() -> None:
    a = _nguon("https://vnexpress.net/a")
    ev = [_bc("e1", a.id), _bc("e2", a.id)]
    canh = [
        DependencyEdge(
            source_a="e1",
            source_b="e2",
            signal=DependencySignal.NEAR_DUPLICATE_SAME_LANGUAGE,
            weight=0.95,
        )
    ]

    (h,) = lap_ho_so_nguon([a], ev, canh, NHOM)

    assert h.trung_voi_source_ids == []


def test_khong_cau_hinh_nhom_thi_van_chay_va_khong_bia_nhan() -> None:
    s = _nguon("https://chinhphu.vn/a")
    (h,) = lap_ho_so_nguon([s], [], [], {})

    assert h.nhan_phan_loai == NHAN_KHONG_PHAN_LOAI
    assert h.ten_hien_thi == "chinhphu.vn"


def test_moi_ma_lay_qua_that_deu_co_nhan_tieng_viet() -> None:
    """Mã nào pipeline thật sinh ra mà bảng dịch thiếu thì người đọc nhận
    nguyên chuỗi mã trong giao diện — lỗi chỉ lộ khi nhìn đầu ra thật."""
    for ma in [
        "search_api",
        "browser_fallback",
        "browser_fallback:pdf",
        "connector:openalex",
        "connector:openalex+pdf",
    ]:
        (h,) = lap_ho_so_nguon([_nguon("https://a.vn/x", retrieved_via=ma)], [], [], NHOM)
        assert "_" not in h.lay_qua and ":" not in h.lay_qua, (ma, h.lay_qua)

    (h,) = lap_ho_so_nguon([_nguon("https://a.vn/x", retrieved_via="browser_fallback:pdf")], [], [], NHOM)
    assert "PDF" in h.lay_qua
