"""TN1: bóc tách cùng nguồn với 3 phiên bản văn bản (14/11/2026)."""
from fakes import FakeEmbeddingModel, FakeLLMClient

from vi_research_agent.config import load_config
from vi_research_agent.danh_gia import tn1

SACH = "Kinh tế tư nhân đóng góp lớn cho ngân sách nhà nước. Năm 2025 tăng 8%."
LOI = "Kinh tế tư nhn đóng góp lớn cho ngn sách nhà nước. Năm 2025 tăng 8%."
PLAN = {"original_query": "Kinh tế tư nhân?", "sub_queries": [{"id": "sq1", "text": "kinh tế tư nhân", "priority": 1}]}
ITEM = dict(id="KT-01|s1", cau_hoi="KT-01", url="https://a.vn", plan=PLAN,
            van_ban=dict(loi=LOI, khoi_phuc=SACH, tai_lai=SACH))


def test_so_tu_loi_doi_chieu_ban_sach():
    s = tn1.tu_vung_sach(SACH)
    assert tn1.so_tu_loi(LOI, s) == 2 and tn1.so_tu_loi(SACH, s) == 0
    assert tn1.so_tu_loi("đường kính 5 cm, 3 mm", s) == 0


def test_chay_mot_va_tong_hop(monkeypatch):
    monkeypatch.setattr("vi_research_agent.pipeline.step3_extraction.segment_words", lambda t, s="": t.split())
    cfg = load_config()
    bg = []
    for d in tn1.DIEU_KIEN:
        q = ITEM["van_ban"][d].split(". ")[0] + "."
        llm = FakeLLMClient(json_responses=[{"items": [{"claim": "KTTN đóng góp ngân sách", "quote": q, "sub_query_id": "sq1"}]}] * 3)
        bg.append(tn1.chay_mot(ITEM, d, llm, FakeEmbeddingModel(), cfg))
    assert [r["so_trich_dan_con_loi"] for r in bg] == [1, 0, 0]
    kq = tn1.tong_hop(bg, B=50)
    assert kq["so_nguon_du_3_dieu_kien"] == 1 and kq["so_trich_dan_con_loi"]["khoi_phuc-loi"]["hieu"] == -1.0
