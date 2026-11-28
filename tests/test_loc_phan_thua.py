"""Lọc phần thừa trước khi cắt cửa sổ bước 3 (15/11/2026)."""
from fakes import FakeEmbeddingModel, FakeLLMClient

from vi_research_agent.models.schemas import ResearchPlan, Source, SubQuery
from vi_research_agent.pipeline import step3_extraction as s3
from vi_research_agent.preprocessing.loc_phan_thua import loc_phan_thua

MENU = "\n".join(f"[Mục {i}](/muc-{i}.htm \"Mục {i}\")" for i in range(40))
BAI = ("Theo Bộ Tài chính, thu ngân sách quý I/2026 đạt 650 nghìn tỷ đồng, tăng 12% so với cùng kỳ năm trước.  \n"
       "Bộ trưởng cho biết nguồn thu chủ yếu đến từ khu vực doanh nghiệp tư nhân.")
VB = MENU + "\n![logo](https://a.vn/logo.png)\n" + BAI + "\n" + MENU + "\n- 55–58% GDP\n* Chia sẻ\n| Bậc | Thuế suất |"


def test_bo_menu_giu_van_xuoi_so_lieu_va_bang():
    ra = loc_phan_thua(VB)
    assert "[Mục 3]" not in ra and "logo.png" not in ra and "* Chia sẻ" not in ra
    assert BAI in ra                       # giữ NGUYÊN hai dòng kề nhau, kể cả khoảng trắng cuối dòng
    assert "- 55–58% GDP" in ra and "| Bậc | Thuế suất |" in ra


def test_chi_bo_tron_dong_khong_sua_ky_tu():
    ra = loc_phan_thua(VB)
    goc = set(VB.split("\n"))
    assert all(l in goc for l in ra.split("\n"))


def test_doan_van_co_lien_ket_van_duoc_giu():
    l = "Theo [Bộ Tài chính](https://mof.gov.vn), thu ngân sách tăng mạnh nhờ doanh nghiệp tư nhân và đầu tư công."
    assert loc_phan_thua(l) == l


def _plan():
    return ResearchPlan(original_query="Thu ngân sách?", sub_queries=[SubQuery(id="sq1", text="thu ngân sách", priority=1)])


def test_buoc3_dua_bai_vao_cua_so_khi_bat_loc(monkeypatch):
    monkeypatch.setattr(s3, "segment_words", lambda t, s="": t.split())
    monkeypatch.setattr(s3, "_MAX_SOURCE_CHARS_FOR_PROMPT", len(MENU) + 50)
    src = Source(id="a", url="https://a.vn", raw_text=VB)
    for loc, co_bai in ((False, False), (True, True)):
        llm = FakeLLMClient(json_responses=[{"items": []}])
        s3.extract_evidence(_plan(), [src], llm, FakeEmbeddingModel(), loc_phan_thua=loc)
        assert ("650 nghìn tỷ" in llm.calls[0]["messages"][0].content) is co_bai


def test_trich_dan_tu_cua_so_loc_van_khop_nguyen_van(monkeypatch):
    monkeypatch.setattr(s3, "segment_words", lambda t, s="": t.split())
    q = BAI.split("  \n")[0]
    llm = FakeLLMClient(json_responses=[{"items": [{"claim": "Thu ngân sách quý I tăng 12%", "quote": q, "sub_query_id": "sq1"}]}])
    _, ev, tk = s3.extract_evidence(_plan(), [Source(id="a", url="https://a.vn", raw_text=VB)], llm, FakeEmbeddingModel(), loc_phan_thua=True)
    assert len(ev) == 1 and ev[0].quote in VB and tk.so_trich_dan_khong_nguyen_van == 0


def test_mac_dinh_config_tat():
    from vi_research_agent.config import PreprocessingConfig
    assert PreprocessingConfig().loc_phan_thua is False
