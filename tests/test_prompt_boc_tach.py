"""Biến thể prompt bóc tách + cách so khớp trích dẫn theo hồ sơ mô hình."""
import pytest

from vi_research_agent.config import LLMConfig, LLMModelConfig, load_config
from vi_research_agent.pipeline import step3_extraction as s3
from vi_research_agent.pipeline.prompt_boc_tach import (
    PROMPT_CHAT, PROMPT_GOC, khop_chinh_xac, khop_noi_long, prompt_boc_tach,
)

NGUON = "Theo Bộ Công Thương, xuất khẩu thép sang EU giảm 8,18%  trong quý I/2026. Doanh nghiệp đang điều chỉnh."


def test_prompt_goc_giu_nguyen_ban_cu():
    assert PROMPT_GOC == s3._EXTRACTION_SYSTEM_PROMPT
    assert prompt_boc_tach(None) == PROMPT_GOC and prompt_boc_tach("chat") == PROMPT_CHAT
    with pytest.raises(ValueError):
        prompt_boc_tach("khong_co")


def test_noi_long_bo_qua_khoang_trang_dau_cau_va_tra_doan_goc():
    q = "xuất khẩu thép sang EU giảm 8,18 % trong quý I/2026"
    assert khop_chinh_xac(q, NGUON) is None
    goc = khop_noi_long(q, NGUON)
    assert goc == "xuất khẩu thép sang EU giảm 8,18%  trong quý I/2026"
    assert goc in NGUON


def test_noi_long_khong_nhan_ghep_cau_hay_doi_chu():
    assert khop_noi_long("xuất khẩu thép sang EU giảm mạnh", NGUON) is None
    assert khop_noi_long("Theo Bộ Công Thương, Doanh nghiệp đang điều chỉnh", NGUON) is None


def test_chinh_xac_y_het_hanh_vi_cu():
    assert khop_chinh_xac("XUẤT KHẨU THÉP", NGUON) == "XUẤT KHẨU THÉP"


def _cfg(**report):
    base = dict(provider="anthropic", model="claude-sonnet-5")
    return LLMConfig(
        report=LLMModelConfig(**base),
        scoring=LLMModelConfig(provider="gemini", model="g"),
        local_reader=LLMModelConfig(provider="local", model="l"),
        report_profiles={"q": LLMModelConfig(provider="qwen", model="qwen3.7-plus", prompt_boc_tach="chat", so_khop_trich_dan="noi_long")},
        **report,
    )


def test_ho_so_mang_theo_prompt_va_claude_giu_mac_dinh(monkeypatch):
    monkeypatch.delenv("VIRA_PROMPT_BOC_TACH", raising=False)
    monkeypatch.delenv("VIRA_SO_KHOP_TRICH_DAN", raising=False)
    assert (_cfg().report.prompt_boc_tach, _cfg().report.so_khop_trich_dan) == ("goc", "chinh_xac")
    r = _cfg(report_chon="q").report
    assert (r.provider, r.prompt_boc_tach, r.so_khop_trich_dan) == ("qwen", "chat", "noi_long")


def test_env_ghi_de_de_chay_claude_voi_prompt_moi(monkeypatch):
    monkeypatch.setenv("VIRA_PROMPT_BOC_TACH", "chat")
    monkeypatch.setenv("VIRA_SO_KHOP_TRICH_DAN", "noi_long")
    r = _cfg().report
    assert (r.provider, r.prompt_boc_tach, r.so_khop_trich_dan) == ("anthropic", "chat", "noi_long")


def test_yaml_mac_dinh_claude_goc_qwen_chat(monkeypatch):
    for v in ("VIRA_PROMPT_BOC_TACH", "VIRA_SO_KHOP_TRICH_DAN", "VIRA_REPORT_LLM"):
        monkeypatch.delenv(v, raising=False)
    load_config.cache_clear()
    try:
        llm = load_config().llm
        # Chốt 08/11/2026: Claude viết, qwen_max bóc tách, mọi hồ sơ dùng chat2.
        assert llm.report.provider == "anthropic" and llm.report.prompt_boc_tach == "chat2"
        assert llm.extraction_chon == "qwen_max" and llm.buoc3.model == "qwen3.8-max"
        assert all(p.prompt_boc_tach == "chat2" for p in llm.report_profiles.values())
    finally:
        load_config.cache_clear()


def test_buoc3_dung_prompt_va_doan_goc(monkeypatch):
    from fakes import FakeLLMClient
    from vi_research_agent.models.schemas import ResearchPlan, Source, SubQuery

    plan = ResearchPlan(original_query="CBAM?", sub_queries=[SubQuery(id="a", text="x")])
    src_ = Source(id="s", url="https://a.vn", raw_text=NGUON)
    seen = {}

    def tra(m, s):
        seen["system"] = s
        return {"items": [{"sub_query_id": "a", "claim": "Giảm", "quote": "xuất khẩu thép sang EU giảm 8,18 % trong quý I/2026"}]}

    items, tk = s3._collect_raw_items(plan, [src_], FakeLLMClient(json_responses=[tra]), bien_the_prompt="chat", so_khop="noi_long")
    assert seen["system"].startswith(PROMPT_CHAT) and len(items) == 1 and items[0].quote in NGUON
    assert tk.so_trich_dan_khop_noi_long == 1 and tk.so_trich_dan_khong_nguyen_van == 0
    items2, tk2 = s3._collect_raw_items(plan, [src_], FakeLLMClient(json_responses=[tra]))
    assert items2 == [] and tk2.so_trich_dan_khong_nguyen_van == 1


def test_cong_don_thong_ke_cong_moi_truong():
    from vi_research_agent.models.schemas import ThongKeBocTach, cong_don_thong_ke

    a = ThongKeBocTach(so_muc_giu_lai=3, so_trich_dan_khop_noi_long=2)
    b = ThongKeBocTach(so_muc_giu_lai=4, so_trich_dan_khop_noi_long=5)
    tong = cong_don_thong_ke(a, b)
    assert (tong.so_muc_giu_lai, tong.so_trich_dan_khop_noi_long) == (7, 7)


def test_vai_tro_boc_tach_rieng(monkeypatch):
    """Claude viết, Qwen Max bóc tách: bước 3 lấy mô hình + prompt từ hồ sơ bóc tách."""
    for v in ("VIRA_PROMPT_BOC_TACH", "VIRA_SO_KHOP_TRICH_DAN", "VIRA_EXTRACTION_LLM"):
        monkeypatch.delenv(v, raising=False)
    c = _cfg()
    assert c.extraction is None and c.buoc3 is c.report, "mặc định: dùng chung mô hình viết"
    monkeypatch.setenv("VIRA_EXTRACTION_LLM", "q")
    c = _cfg()
    assert c.report.provider == "anthropic" and c.report.prompt_boc_tach == "goc"
    assert (c.buoc3.provider, c.buoc3.model, c.buoc3.prompt_boc_tach) == ("qwen", "qwen3.7-plus", "chat")
    monkeypatch.setenv("VIRA_EXTRACTION_LLM", "khong_co")
    with pytest.raises(ValueError):
        _cfg()


def test_orchestrator_dung_client_boc_tach_rieng(monkeypatch):
    from fakes import FakeLLMClient
    import test_vong_nghien_cuu as tv

    viet = FakeLLMClient(json_responses=[tv._ke_hoach_mot_nhanh, tv._bao_cao])
    boc = FakeLLMClient(json_responses=[tv._boc_tach(tv._QUOTE_A, "x")])
    a = tv._agent(viet, tv.FakeSearchProvider(default=[tv.Source(url="https://a.vn/1", raw_text=f"Theo hải quan, {tv._QUOTE_A}", language=tv.SourceLanguage.VI)]), max_rounds=1)
    a.extraction_llm = boc
    monkeypatch.setattr("vi_research_agent.pipeline.step3_extraction.segment_words", lambda text, segmenter: text.split())
    a.run("CBAM?")
    assert len(boc.calls) == 1, "bước 3 gọi client bóc tách"
    assert all("Nội dung tài liệu" not in c["messages"][0].content for c in viet.calls), "client viết không bóc tách"


def test_loc_nhan_dinh_meta_chi_bat_cau_noi_ve_tai_lieu():
    from vi_research_agent.pipeline.prompt_boc_tach import la_nhan_dinh_meta

    assert la_nhan_dinh_meta("Tài liệu này tập trung vào phân bón, hoàn toàn không đề cập đến ngành thép.")
    assert la_nhan_dinh_meta("Bằng chứng được cung cấp không đề cập đến xuất khẩu thép của Việt Nam.")
    assert la_nhan_dinh_meta("This document does not mention Vietnam.")
    assert not la_nhan_dinh_meta("Quy định CBAM không đề cập đến sản phẩm hạ nguồn trong giai đoạn đầu.")
    assert not la_nhan_dinh_meta("Ủy ban châu Âu đã xuất bản mười tài liệu hướng dẫn cho nhà khai thác ngoài EU.")


def test_chat2_loc_meta_con_goc_thi_khong(monkeypatch):
    from fakes import FakeLLMClient
    from vi_research_agent.models.schemas import ResearchPlan, Source, SubQuery
    from vi_research_agent.pipeline.prompt_boc_tach import PROMPT_CHAT2

    plan = ResearchPlan(original_query="CBAM?", sub_queries=[SubQuery(id="a", text="x")])
    src_ = Source(id="s", url="https://a.vn", raw_text=NGUON)
    meta = {"sub_query_id": None, "claim": "Tài liệu này không đề cập đến CBAM.", "quote": "Doanh nghiệp đang điều chỉnh."}
    tra = lambda m, s: {"items": [meta]}  # noqa: E731
    items, tk = s3._collect_raw_items(plan, [src_], FakeLLMClient(json_responses=[tra]), bien_the_prompt="chat2", so_khop="noi_long")
    assert items == [] and tk.so_nhan_dinh_meta == 1
    items, tk = s3._collect_raw_items(plan, [src_], FakeLLMClient(json_responses=[tra]), bien_the_prompt="chat")
    assert len(items) == 1 and tk.so_nhan_dinh_meta == 0, "chat giữ đúng hành vi cũ"
    assert "KHÔNG thêm năm, ngày tháng" in PROMPT_CHAT2 and PROMPT_CHAT2.endswith(PROMPT_CHAT.split("Trả lời bằng JSON:")[1])
