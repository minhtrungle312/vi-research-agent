"""Client Qwen + chọn hồ sơ mô hình viết báo cáo — giả lập SDK, không gọi mạng."""
from types import SimpleNamespace

import pytest

from vi_research_agent.config import LLMConfig, LLMModelConfig, load_config
from vi_research_agent.llm.base import LLMMessage, PhanHoiBiCat, PhanHoiRong
from vi_research_agent.llm.factory import _build
from vi_research_agent.llm.nhat_ky import NhatKyBoNho
from vi_research_agent.llm.qwen_client import ENDPOINT_MAC_DINH, QwenLLMClient


class _Completions:
    def __init__(self, text, finish_reason="stop", model_tra_ve="qwen3.7-plus-2026-08-01"):
        self.text, self.finish_reason, self.model_tra_ve = text, finish_reason, model_tra_ve
        self.calls = []

    def create(self, **kw):
        self.calls.append(kw)
        return SimpleNamespace(
            model=self.model_tra_ve,
            choices=[
                SimpleNamespace(
                    message=SimpleNamespace(content=self.text), finish_reason=self.finish_reason
                )
            ],
            usage=SimpleNamespace(prompt_tokens=12, completion_tokens=34),
        )


def _client(monkeypatch, text='{"items": []}', finish_reason="stop", **kw):
    monkeypatch.setenv("DASHSCOPE_API_KEY", "khoa-thu")
    monkeypatch.delenv("DASHSCOPE_BASE_URL", raising=False)
    c = QwenLLMClient("qwen3.7-plus", **kw)
    comp = _Completions(text, finish_reason)
    c._client = SimpleNamespace(chat=SimpleNamespace(completions=comp))
    return c, comp


_HOI = [LLMMessage(role="user", content="Bóc tách nhận định.")]


# --- client -----------------------------------------------------------------


def test_factory_dung_endpoint_singapore_va_khoa_rieng(monkeypatch):
    monkeypatch.setenv("DASHSCOPE_API_KEY", "khoa-thu")
    monkeypatch.delenv("DASHSCOPE_BASE_URL", raising=False)
    c = _build(LLMModelConfig(provider="qwen", model="qwen3.7-plus", max_tokens=5000))
    assert isinstance(c, QwenLLMClient)
    assert c._client.api_key == "khoa-thu"
    assert str(c._client.base_url).rstrip("/") == ENDPOINT_MAC_DINH
    assert c.max_tokens_mac_dinh == 5000


def test_endpoint_doi_duoc_qua_bien_moi_truong(monkeypatch):
    monkeypatch.setenv("DASHSCOPE_API_KEY", "k")
    monkeypatch.setenv("DASHSCOPE_BASE_URL", "https://dashscope-us.aliyuncs.com/compatible-mode/v1")
    assert "dashscope-us" in QwenLLMClient("qwen3.7-plus").endpoint


def test_thieu_khoa_bao_ro_ten_bien(monkeypatch):
    monkeypatch.delenv("DASHSCOPE_API_KEY", raising=False)
    with pytest.raises(ValueError, match="DASHSCOPE_API_KEY"):
        QwenLLMClient("qwen3.7-plus")


def test_mac_dinh_tat_suy_nghi_va_gui_tran_token(monkeypatch):
    c, comp = _client(monkeypatch)
    assert c.complete_json(_HOI) == {"items": []}
    goi = comp.calls[0]
    assert goi["extra_body"] == {"enable_thinking": False}
    assert goi["max_tokens"] == 8192, "không còn trần 4096 gắn cứng như client OpenAI"
    assert goi["messages"][0]["role"] == "system", "chỉ dẫn JSON đi qua system prompt"


def test_thinking_adaptive_thi_bat_suy_nghi(monkeypatch):
    c, comp = _client(monkeypatch, thinking="adaptive")
    c.complete(_HOI)
    assert comp.calls[0]["extra_body"] == {"enable_thinking": True}


def test_noi_goi_truyen_max_tokens_thi_thang(monkeypatch):
    c, comp = _client(monkeypatch, max_tokens=8192)
    c.complete(_HOI, max_tokens=2048)
    assert comp.calls[0]["max_tokens"] == 2048


def test_bi_cat_o_tran_bao_phan_hoi_bi_cat(monkeypatch):
    c, _ = _client(monkeypatch, text='{"cau": [{"text_vi": "dở', finish_reason="length")
    with pytest.raises(PhanHoiBiCat, match="max_tokens=8192"):
        c.complete(_HOI)


def test_tra_rong_bao_phan_hoi_rong(monkeypatch):
    c, _ = _client(monkeypatch, text="   ")
    with pytest.raises(PhanHoiRong):
        c.complete(_HOI)


def test_nhat_ky_ghi_token_stop_reason_va_ten_model_tra_ve(monkeypatch):
    c, _ = _client(monkeypatch)
    nk = NhatKyBoNho()
    c.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r1", provider="qwen")
    c.complete_json(_HOI)
    dong = nk.ban_ghi[-1]
    assert (dong["token_in"], dong["token_out"]) == (12, 34)
    assert dong["stop_reason"] == "stop"
    assert dong["model_tra_ve"] == "qwen3.7-plus-2026-08-01"
    assert dong["parsed_ok"] is True


def test_luot_bi_cat_van_xuong_nhat_ky(monkeypatch):
    """Lượt bị cắt đã tốn tiền: phải có trong nhật ký kể cả khi client ném lỗi."""
    c, _ = _client(monkeypatch, text='{"cau": [', finish_reason="length")
    nk = NhatKyBoNho()
    c.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r1", provider="qwen")
    with pytest.raises(PhanHoiBiCat):
        c.complete_json(_HOI)
    assert nk.ban_ghi and nk.ban_ghi[-1]["stop_reason"] == "length"


# --- chọn hồ sơ (switch option, Claude vẫn giữ nguyên) ------------------------


def _llm_cfg(**kw):
    return LLMConfig(
        report=LLMModelConfig(provider="anthropic", model="claude-sonnet-5"),
        scoring=LLMModelConfig(provider="gemini", model="gemini-3.8-flash"),
        local_reader=LLMModelConfig(provider="local", model="q", endpoint="http://x"),
        report_profiles={"qwen_plus": LLMModelConfig(provider="qwen", model="qwen3.7-plus")},
        **kw,
    )


def test_khong_chon_hoac_chon_claude_thi_giu_claude():
    for chon in (None, "", "claude"):
        assert _llm_cfg(report_chon=chon).report.provider == "anthropic"


def test_chon_ho_so_qwen_doi_ca_provider_lan_model():
    r = _llm_cfg(report_chon="qwen_plus").report
    assert (r.provider, r.model) == ("qwen", "qwen3.7-plus")


def test_chon_ho_so_khong_ton_tai_bao_loi_ro():
    with pytest.raises(ValueError, match="qwen_max"):
        _llm_cfg(report_chon="qwen_max")


def test_config_mac_dinh_van_la_claude_va_co_hai_ho_so_qwen(monkeypatch):
    monkeypatch.delenv("VIRA_REPORT_LLM", raising=False)
    monkeypatch.delenv("VIRA_REPORT_LLM_PROVIDER", raising=False)
    load_config.cache_clear()
    llm = load_config().llm
    assert llm.report.provider == "anthropic"
    assert {"qwen_plus", "qwen_flash"} <= set(llm.report_profiles)
    assert all(p.provider == "qwen" and p.thinking == "disabled" for p in llm.report_profiles.values())
    load_config.cache_clear()


def test_bien_moi_truong_doi_ho_so_va_factory_dung_client_qwen(monkeypatch):
    monkeypatch.setenv("VIRA_REPORT_LLM", "qwen_plus")
    monkeypatch.setenv("DASHSCOPE_API_KEY", "k")
    load_config.cache_clear()
    try:
        r = load_config().llm.report
        assert r.provider == "qwen"
        assert isinstance(_build(r), QwenLLMClient)
    finally:
        load_config.cache_clear()

