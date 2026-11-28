"""Câu thuật lại bất đồng phải trích cả hai bên (14/11/2026)."""
from vi_research_agent.models.schemas import CitedStatement, EvidenceConflict, ExtractedEvidence
from vi_research_agent.report import sections as S
from vi_research_agent.report.verify import bo_sung_ben_kia_bat_dong


def _ev(i, q, src="s" ):
    return ExtractedEvidence(id=i, claim_id="c" + i, source_id=src + i, quote=q)


EV = {e.id: e for e in [
    _ev("a", "ADB dự báo tăng trưởng 2026 đạt 6,4%."),
    _ev("b", "Trong báo cáo tháng 9, ADB nâng dự báo 2026 lên 7,8%."),
    _ev("x", "Một bằng chứng khác không liên quan, năm 2019."),
]}
CF = [EvidenceConflict(evidence_id_a="a", evidence_id_b="b", loai="cap_nhat", mo_ta="6,4% so với 7,8%")]


def test_them_ben_kia_khi_so_chi_co_o_ben_kia():
    c = CitedStatement(claim_id="ca", text_vi="ADB dự báo 6,4%, sau đó nâng lên 7,8%.", text_en="", evidence_ids=["a"], source_urls=["u-a"])
    n = bo_sung_ben_kia_bat_dong([c], CF, EV, {"sb": "u-b"})
    assert n == 1 and c.evidence_ids == ["a", "b"] and c.source_urls == ["u-a", "u-b"]


def test_khong_them_khi_cau_khong_dung_so_ben_kia():
    c = CitedStatement(claim_id="ca", text_vi="ADB dự báo 6,4%.", text_en="", evidence_ids=["a"])
    assert bo_sung_ben_kia_bat_dong([c], CF, EV) == 0 and c.evidence_ids == ["a"]


def test_khong_them_khi_da_trich_ca_hai_hoac_khong_lien_quan():
    c1 = CitedStatement(claim_id="ca", text_vi="6,4% và 7,8%.", text_en="", evidence_ids=["a", "b"])
    c2 = CitedStatement(claim_id="cx", text_vi="Năm 2019 có 7,8%.", text_en="", evidence_ids=["x"])
    assert bo_sung_ben_kia_bat_dong([c1, c2], CF, EV) == 0
    assert c1.evidence_ids == ["a", "b"] and c2.evidence_ids == ["x"]


def test_khoi_bat_dong_day_du_in_id_ca_hai_ben_va_cho_phep_trich():
    cu = S._khoi_bat_dong(CF, {"a"})
    moi = S._khoi_bat_dong(CF, {"a"}, EV)
    assert "[b]" not in cu and "[a]" in moi and "[b]" in moi and "CẢ HAI" in moi
    assert S._id_ben_kia(CF, {"a"}, "day_du") == {"a", "b"}
    assert S._id_ben_kia(CF, {"a"}, "hau_kiem") == set() and S._id_ben_kia(CF, {"x"}, "day_du") == set()


def test_mac_dinh_pydantic_la_hanh_vi_cu():
    from vi_research_agent.config import ReportConfig
    assert ReportConfig().bat_dong_trich_hai_ben == "tat"
