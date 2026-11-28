"""Khôi phục chữ â/Â bị xoá (preprocessing/khoi_phuc_a.py, 14/11/2026)."""
from vi_research_agent.models.schemas import ExtractedEvidence, Source
from vi_research_agent.preprocessing import khoi_phuc_a as KP

MH = KP.nap()


def test_khoi_phuc_cac_dang_thuong_gap():
    for loi, dung in [("kinh tế tư nhn", "kinh tế tư nhân"), ("thu ngn sách", "thu ngân sách"),
                      ("Liên minh chu u", "Liên minh châu Âu"), ("Cu lạc bộ", "Câu lạc bộ"),
                      ("mùa xun", "mùa xuân"), ("NGN HÀNG THƯƠNG MẠI", "NGN HÀNG THƯƠNG MẠI")]:
        # từ viết hoa ≤ 3 chữ bị bỏ qua có chủ ý (VN, CP, DN) — giới hạn đã biết
        assert KP.khoi_phuc(loi, MH).van_ban == dung, loi


def test_khong_dung_viet_tat_url_va_tu_co_nguyen_am_khac():
    for t in ["Công ty CP Sữa VN", "xem tại chinhphu.vn/abc", "du lịch và khu vực", "vien thong lien"]:
        assert KP.khoi_phuc(t, MH).van_ban == t, t


def test_anh_xa_vi_tri_va_trich_dan_giu_nguyen_van():
    goc = "Mở đầu. Kinh tế tư nhn đóng góp 50% ngn sách. Kết."
    kq = KP.khoi_phuc(goc, MH)
    q = KP.khoi_phuc_trich_dan("Kinh tế tư nhn đóng góp 50% ngn sách.", goc, kq, MH)
    assert q == "Kinh tế tư nhân đóng góp 50% ngân sách." and q in kq.van_ban


def test_khoi_phuc_nguon_chi_dung_nguon_bi_loi():
    loi = "Kinh tế tư nhn và dn số. " * 20 + "Đầu tư chất lượng, tận dụng thật nhiều, mật độ cập nhật, lẫn nhau. " * 20
    sach = "Kinh tế tư nhân và dân số. " * 20 + "Đầu tư chất lượng, tận dụng thật nhiều. " * 20
    a, b = Source(id="a", url="https://a", raw_text=loi), Source(id="b", url="https://b", raw_text=sach)
    e = ExtractedEvidence(id="e", claim_id="c", source_id="a", quote="Kinh tế tư nhn và dn số.")
    tk = KP.khoi_phuc_nguon([a, b], [e], MH)
    assert tk["so_nguon_khoi_phuc_a"] == 1 and b.raw_text == sach
    assert e.quote == "Kinh tế tư nhân và dân số." and e.quote in a.raw_text and "khoi_phuc_a" in a.retrieved_via


def test_mac_dinh_config_tat():
    from vi_research_agent.config import SearchConfig
    assert SearchConfig(provider="tavily").khoi_phuc_mat_ky_tu is False
