"""Client Gemini (mô hình chấm điểm) — giả lập SDK, không gọi mạng."""
from types import SimpleNamespace

import pytest

from vi_research_agent.config import LLMModelConfig, load_config
from vi_research_agent.llm.base import LLMMessage
from vi_research_agent.llm.factory import _build
from vi_research_agent.llm.gemini_client import ENDPOINT_MAC_DINH, GeminiLLMClient
from vi_research_agent.llm.nhat_ky import NhatKyBoNho


class _Completions:
    def __init__(self, text):
        self.text = text
        self.calls = []

    def create(self, **kw):
        self.calls.append(kw)
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content=self.text))],
            usage=SimpleNamespace(prompt_tokens=12, completion_tokens=34),
        )


def _client(monkeypatch, text='{"ket_qua": []}', **kw):
    monkeypatch.setenv("GEMINI_API_KEY", "khoa-thu")
    c = GeminiLLMClient("gemini-3.8-flash", **kw)
    comp = _Completions(text)
    c._client = SimpleNamespace(chat=SimpleNamespace(completions=comp))
    return c, comp


def test_factory_dung_endpoint_gemini_va_khoa_rieng(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "khoa-thu")
    c = _build(LLMModelConfig(provider="gemini", model="gemini-3.8-flash"))
    assert isinstance(c, GeminiLLMClient)
    assert c._client.api_key == "khoa-thu"
    assert str(c._client.base_url) == ENDPOINT_MAC_DINH


def test_thieu_khoa_bao_ro_ten_bien(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GEMINI_API_KEY"):
        GeminiLLMClient("gemini-3.8-flash")


def test_gui_dung_tham_so_va_parse_json(monkeypatch):
    c, comp = _client(monkeypatch)
    kq = c.complete_json([LLMMessage(role="user", content="Hai nhận định có mâu thuẫn không?")], max_tokens=4096)
    assert kq == {"ket_qua": []}
    goi = comp.calls[0]
    assert goi["model"] == "gemini-3.8-flash"
    assert goi["reasoning_effort"] == "low"
    assert goi["max_tokens"] == 4096
    assert goi["messages"][0]["role"] == "system", "chỉ dẫn JSON phải đi qua system prompt"


def test_khong_truyen_max_tokens_thi_khong_gui(monkeypatch):
    c, comp = _client(monkeypatch, text="ok", reasoning_effort=None)
    c.complete([LLMMessage(role="user", content="x")])
    assert "max_tokens" not in comp.calls[0] and "reasoning_effort" not in comp.calls[0]


def test_nhat_ky_ghi_token_cua_gemini(monkeypatch):
    c, _ = _client(monkeypatch)
    nk = NhatKyBoNho()
    c.gan_nhat_ky(nk, vai_tro="scoring", run_id="r1", provider="gemini")
    c.complete_json([LLMMessage(role="user", content="x")])
    dong = nk.ban_ghi[-1]
    assert (dong["token_in"], dong["token_out"]) == (12, 34)


def test_cau_hinh_mac_dinh_cham_diem_bang_gemini():
    load_config.cache_clear()
    sc = load_config().llm.scoring
    assert sc.provider == "gemini" and "REPLACE_ME" not in sc.model
