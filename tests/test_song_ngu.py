"""Đo nhất quán song ngữ (danh_gia/song_ngu.py, 14/11/2026)."""
from vi_research_agent.danh_gia import song_ngu as SN
from vi_research_agent.terminology.glossary import Glossary


def test_so_khop_qua_quy_uoc_va_don_vi():
    for vi, en in [("Phạt tối đa 100.000.000 đồng", "a fine of up to VND 100 million"),
                   ("ngày 04/5/2025", "on May 4, 2025"), ("tăng 6,4%", "rose 6.4%"),
                   ("1.500 tỷ đồng", "VND 1.5 trillion"), ("78,1 nghìn tỷ đồng", "VND 78.1 trillion"),
                   ("nhóm 3 nước", "top three countries")]:
        assert SN.lech_so(vi, en) == ([], []), (vi, en)


def test_so_lech_that_bi_bat():
    assert SN.lech_so("khởi công tháng 12/2027", "construction will start") == (["12", "2027"], [])
    assert SN.lech_so("ban hành", "issued on June 8, 2026")[1] == ["8", "2026"]


def test_thuat_ngu_viet_hoa_chi_khop_khi_viet_hoa_giua_cau():
    assert not SN._co_trong_cau_vi("Điều", "cải cách điều kiện kinh doanh")
    assert SN._co_trong_cau_vi("Điều", "theo Điều 4 Luật Doanh nghiệp")
    assert not SN._co_trong_cau_vi("Điều", "Điều kiện là ...")      # đầu câu
    assert SN._co_trong_cau_vi("tài chính", "Bộ Tài chính")


def test_khop_bien_the_tu_va_viet_tat():
    assert SN.co_thuat_ngu("weak financial capacity", SN.bien_the_en("finance"))
    assert SN.co_thuat_ngu("the graduation exam", SN.bien_the_en("graduate"))
    assert SN.co_thuat_ngu("CPI rose 3%", SN.bien_the_en({"en": "Consumer Price Index (CPI)"}))
    assert not SN.co_thuat_ngu("the reform agenda", SN.bien_the_en("innovation"))


def test_do_cau_va_tong_hop():
    g = Glossary({"đồ thị phụ thuộc": "dependency graph"})
    d = SN.do_cau({"text_vi": "Đồ thị phụ thuộc có 5 cạnh.", "text_en": "The dependency graph has 5 edges.", "evidence_ids": ["a"]}, g)
    assert d["thuat_ngu"] == ["đồ thị phụ thuộc"] and d["thuat_ngu_khop"] == ["đồ thị phụ thuộc"] and not d["thieu_o_en"]
    t = SN.tong_hop([d])
    assert t["cau_so_khop_hai_chieu"] == 1 and t["lan_thuat_ngu_khop"] == 1
