"""Ba tín hiệu phụ thuộc theo nguồn gốc (15/11/2026)."""
from vi_research_agent.evidence import toan_van as TV
from vi_research_agent.evidence.tin_hieu_provenance import (
    ban_do_ten_bao,
    cung_van_ban_goc,
    dan_nguon,
    tin_hieu_provenance,
    trung_nguyen_van,
)

BAI = ("Bộ Tài chính cho biết thu ngân sách quý I/2026 đạt 650 nghìn tỷ đồng, "
       "tăng 12% so với cùng kỳ năm trước, trong đó thu nội địa chiếm 82%.")
BAI_DANG_LAI = "Tin tức: " + BAI + " Nguồn: Cổng thông tin."
BAI_KHAC = ("Thu ngân sách ba tháng đầu năm nay vượt dự toán; lãnh đạo ngành tài chính "
            "đánh giá kết quả tích cực nhờ sản xuất phục hồi.")


def test_trung_nguyen_van_bat_ban_dang_lai_va_bo_qua_bai_viet_lai():
    bat, ct = trung_nguyen_van(BAI, BAI_DANG_LAI)
    assert bat and ct["containment"] > 0.5
    assert not trung_nguyen_van(BAI, BAI_KHAC)[0]


def test_trung_nguyen_van_thieu_van_ban_tra_none():
    bat, ct = trung_nguyen_van(BAI, "")
    assert bat is False and ct["containment"] is None


def test_dan_nguon_theo_lien_ket_html():
    html = '<p>Theo bài viết <a href="https://vnexpress.net/bai-abc.html">tại đây</a></p>'
    bat, ct = dan_nguon("nội dung", "https://vnexpress.net/bai-abc.html", html_a=html)
    assert bat and ct["lien_ket"]


def test_dan_nguon_doi_hoi_ngu_canh_khong_nhan_ten_suong():
    # Nhắc tên suông (box tin liên quan) KHÔNG tính; phải có ngữ cảnh dẫn nguồn.
    assert not dan_nguon("Đọc thêm trên vnexpress mục kinh doanh.", "https://vnexpress.net/x")[0]
    assert dan_nguon("Theo VnExpress, thu ngân sách tăng.", "https://vnexpress.net/x")[0]
    assert dan_nguon("VnExpress cho biết thu ngân sách tăng.", "https://vnexpress.net/x")[0]


def test_cung_van_ban_goc_theo_so_hieu():
    a = "Chính phủ ban hành Nghị định 168/2026/NĐ-CP về xử phạt giao thông."
    b = "Mức phạt mới áp dụng theo Nghị định số 168/2026/NĐ-CP từ ngày 1/1."
    assert cung_van_ban_goc(a, b)[0]
    assert not cung_van_ban_goc(a, "Một bài khác không nhắc văn bản nào.")[0]


def test_ban_do_ten_bao_can_it_nhat_hai_bai_cung_mien():
    bd = ban_do_ten_bao({
        "https://vnexpress.net/a": "Tin A - VnExpress",
        "https://vnexpress.net/b": "Tin B - VnExpress",
        "https://khac.vn/c": "Tin C - Báo Khác",
    })
    assert bd["vnexpress.net"] == {"vnexpress"}
    assert "khac.vn" not in bd


def test_tin_hieu_gop_tra_du_ba_co():
    kq = tin_hieu_provenance(text_a=BAI, text_b=BAI_DANG_LAI,
                             url_a="https://a.vn/1", url_b="https://b.vn/2")
    assert kq["bat"] and kq["trung_nguyen_van"] and set(kq["chi_tiet"]) == {"trung", "dan_a_b", "dan_b_a", "van_ban"}


def test_kho_toan_van_chi_ghi_de_khi_dai_hon(tmp_path):
    u = "https://vi.du/bai-1"
    TV.luu(u, text="ngắn", html="<p>x</p>", thu_muc=tmp_path)
    assert TV.doc(u, tmp_path)["text"] == "ngắn"
    assert TV.doc_html(u, tmp_path) == "<p>x</p>"
    # bản của lần chạy dài hơn -> giữ bản cũ
    assert TV.van_ban(u, "văn bản dài hơn nhiều", thu_muc=tmp_path) == "văn bản dài hơn nhiều"
    assert TV.van_ban(u, "x", thu_muc=tmp_path) == "ngắn"
    assert TV.doc("https://chua.co/bao-gio", tmp_path) is None
