"""Đối chiếu chấm dịch người – mô hình (15/11/2026)."""
from fakes import FakeLLMClient

from vi_research_agent.danh_gia.cham_dich import cham_mot, doi_chieu, kappa_bac_hai


def test_cham_mot_doc_json_va_ep_nhan_loi():
    llm = FakeLLMClient(json_responses=[{"dung_nghia": 3, "tu_nhien": 5, "loi": "la", "ly_do": "x"}])
    d = cham_mot({"ma": "D001", "vi": "Tăng 8,18%.", "en": "Up 8.2%."}, llm)
    assert d == {"ma": "D001", "dung_nghia": 3, "tu_nhien": 5, "loi": "khac", "ly_do": "x"}


def test_kappa_bac_hai_trung_hoan_toan_va_doi_xung():
    assert abs(kappa_bac_hai([1, 3, 5, 5], [1, 3, 5, 5]) - 1) < 1e-9
    a, b = [5, 4, 3, 5, 2], [4, 4, 3, 5, 3]
    assert abs(kappa_bac_hai(a, b) - kappa_bac_hai(b, a)) < 1e-9


def test_doi_chieu_dem_loi_dang_ke():
    n = {f"D{i}": {"dung_nghia": s, "tu_nhien": 5, "loi": "khong"} for i, s in enumerate([5, 5, 3, 2, 4, 5])}
    m = {f"D{i}": {"dung_nghia": s, "tu_nhien": 4, "loi": "khong"} for i, s in enumerate([5, 4, 3, 3, 4, 5])}
    kq = doi_chieu(n, m, {k: "ngau_nhien" for k in n}, B=50)
    assert kq["so_muc"] == 6 and kq["phat_hien_loi_dang_ke"] == {"nguoi_co_loi": 2, "mo_hinh_co_loi": 2, "ca_hai": 2}
    assert kq["dung_nghia"]["spearman"] > 0.8
