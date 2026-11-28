"""Test phát hiện bất đồng giữa các nguồn (``evidence/conflict.py``).

Hai tầng được test tách nhau vì chúng hỏng theo hai kiểu khác nhau: tầng lọc
luật hỏng thì cặp mâu thuẫn không bao giờ tới được model phân xử (mất recall,
im lặng), tầng phân xử hỏng thì cặp đồng thuận bị gọi thành mâu thuẫn (mất
precision, ồn ào).
"""
from __future__ import annotations

from fakes import FakeLLMClient

from vi_research_agent.evidence.conflict import (
    _chuan_hoa_so,
    phan_xu_cap,
    phat_hien_bat_dong,
    tim_cap_ung_vien,
)
from vi_research_agent.models.schemas import (
    Claim,
    DependencyEdge,
    DependencySignal,
    ExtractedEvidence,
    Source,
)


def _nguon(url: str) -> Source:
    return Source(url=url)


def _bc(source: Source, claim: Claim, quote: str, ev_id: str) -> ExtractedEvidence:
    return ExtractedEvidence(id=ev_id, source_id=source.id, claim_id=claim.id, quote=quote)


def test_so_kieu_viet_nam_doc_dung_quy_uoc_dau():
    """``1.000.000`` là một triệu, ``1,5`` là một phẩy năm — ngược tiếng Anh.

    Đọc nhầm quy ước này biến một con số thành con số khác hẳn rồi báo là
    hai nguồn lệch nhau, tức tự chế ra bất đồng không có thật.
    """
    assert _chuan_hoa_so("1.000.000") == 1_000_000
    assert _chuan_hoa_so("1,5") == 1.5
    assert _chuan_hoa_so("12%") == 12
    assert _chuan_hoa_so("không phải số") is None


def test_cung_con_so_thi_khong_phai_ung_vien():
    c = Claim(text="Thuế suất", sub_query_id="sq1")
    a, b = _nguon("https://a.vn"), _nguon("https://b.vn")
    ev = [
        _bc(a, c, "Thuế suất áp dụng là 10% từ năm 2025.", "e1"),
        _bc(b, c, "Mức 10% được giữ nguyên trong năm 2025.", "e2"),
    ]
    assert tim_cap_ung_vien([c], ev, []) == []


def test_lech_so_va_trai_nghia_deu_thanh_ung_vien():
    c = Claim(text="Sản lượng", sub_query_id="sq1")
    a, b = _nguon("https://a.vn"), _nguon("https://b.vn")
    lech_so = [
        _bc(a, c, "Sản lượng đạt 120 nghìn tấn.", "e1"),
        _bc(b, c, "Sản lượng đạt 95 nghìn tấn.", "e2"),
    ]
    assert len(tim_cap_ung_vien([c], lech_so, [])) == 1

    trai_nghia = [
        _bc(a, c, "Bộ cho phép tiếp tục xuất khẩu.", "e3"),
        _bc(b, c, "Bộ cấm xuất khẩu mặt hàng này.", "e4"),
    ]
    assert len(tim_cap_ung_vien([c], trai_nghia, [])) == 1


def test_bo_cap_cung_mot_nguon():
    """Một bài tự nói ngược mình không phải bất đồng GIỮA các nguồn, và người
    đọc không có cách nào xử lý thông tin đó."""
    c = Claim(text="Sản lượng", sub_query_id="sq1")
    a = _nguon("https://a.vn")
    ev = [
        _bc(a, c, "Sản lượng đạt 120 nghìn tấn.", "e1"),
        _bc(a, c, "Sản lượng đạt 95 nghìn tấn.", "e2"),
    ]
    assert tim_cap_ung_vien([c], ev, []) == []


def test_bo_cap_da_bi_do_thi_ket_luan_la_trung_noi_dung():
    """Hai bằng chứng nối bằng cạnh phụ thuộc là chép lại nhau, không phải
    hai bên tranh luận — lệch số ở đó thường do trích khác đoạn."""
    c = Claim(text="Sản lượng", sub_query_id="sq1")
    a, b = _nguon("https://a.vn"), _nguon("https://baomoi.com/x")
    ev = [
        _bc(a, c, "Sản lượng đạt 120 nghìn tấn.", "e1"),
        _bc(b, c, "Sản lượng đạt 95 nghìn tấn.", "e2"),
    ]
    edges = [
        DependencyEdge(
            source_a="e1",
            source_b="e2",
            signal=DependencySignal.REPUBLISH_OR_SYNDICATION,
            weight=0.9,
        )
    ]
    assert tim_cap_ung_vien([c], ev, edges) == []


def test_chi_ghep_trong_cung_mot_nhanh_ke_hoach():
    """Bất đồng chỉ có nghĩa khi hai bên đang trả lời cùng một câu hỏi."""
    c1 = Claim(text="Xuất khẩu", sub_query_id="sq1")
    c2 = Claim(text="Lạm phát", sub_query_id="sq2")
    a, b = _nguon("https://a.vn"), _nguon("https://b.vn")
    ev = [
        _bc(a, c1, "Xuất khẩu tăng 12%.", "e1"),
        _bc(b, c2, "Lạm phát giảm còn 3%.", "e2"),
    ]
    assert tim_cap_ung_vien([c1, c2], ev, []) == []


def test_max_pairs_cat_bot_va_uu_tien_cap_trung_hai_tin_hieu():
    c = Claim(text="Sản lượng", sub_query_id="sq1")
    a, b, d = _nguon("https://a.vn"), _nguon("https://b.vn"), _nguon("https://d.vn")
    ev = [
        _bc(a, c, "Sản lượng tăng lên 120 nghìn tấn.", "e1"),
        _bc(b, c, "Sản lượng giảm còn 95 nghìn tấn.", "e2"),  # lệch số + trái nghĩa
        _bc(d, c, "Sản lượng đạt 87 nghìn tấn.", "e3"),  # chỉ lệch số
    ]
    cap = tim_cap_ung_vien([c], ev, [], max_pairs=1)
    assert len(cap) == 1
    assert {cap[0][0].id, cap[0][1].id} == {"e1", "e2"}


def test_phan_xu_chi_giu_cap_model_xac_nhan_va_bo_pair_id_la():
    c = Claim(text="Sản lượng", sub_query_id="sq1")
    a, b, d = _nguon("https://a.vn"), _nguon("https://b.vn"), _nguon("https://d.vn")
    e1, e2 = _bc(a, c, "Sản lượng 120 nghìn tấn.", "e1"), _bc(b, c, "Sản lượng 95 nghìn tấn.", "e2")
    e3 = _bc(d, c, "Sản lượng 87 nghìn tấn.", "e3")
    llm = FakeLLMClient(
        [
            {
                "ket_qua": [
                    {"pair_id": "p0", "mau_thuan": True, "loai": "so_lieu", "mo_ta": "120 vs 95"},
                    {"pair_id": "p1", "mau_thuan": False},
                    {"pair_id": "khong-ton-tai", "mau_thuan": True, "loai": "so_lieu", "mo_ta": "x"},
                ]
            }
        ]
    )
    ra = phan_xu_cap([(e1, e2), (e1, e3)], [c], [a, b, d], llm)
    assert len(ra) == 1
    xd = ra[0]
    assert (xd.evidence_id_a, xd.evidence_id_b) == ("e1", "e2")
    assert (xd.source_url_a, xd.source_url_b) == ("https://a.vn", "https://b.vn")
    assert xd.sub_query_id == "sq1"
    assert xd.loai == "so_lieu" and xd.mo_ta == "120 vs 95"


def test_khong_co_ung_vien_thi_khong_goi_model():
    """Trần chi phí: không có gì đáng nghi thì không tốn một token nào."""
    c = Claim(text="Thuế suất", sub_query_id="sq1")
    a, b = _nguon("https://a.vn"), _nguon("https://b.vn")
    ev = [
        _bc(a, c, "Thuế suất là 10%.", "e1"),
        _bc(b, c, "Thuế suất là 10%.", "e2"),
    ]
    llm = FakeLLMClient([{"ket_qua": [{"pair_id": "p0", "mau_thuan": True}]}])
    assert phat_hien_bat_dong([c], ev, [], [a, b], llm) == []
    assert llm.calls == []
