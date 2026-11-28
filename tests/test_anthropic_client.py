"""Client Anthropic — giả lập SDK (streaming), không cần cài anthropic."""
from types import SimpleNamespace

import pytest

from vi_research_agent.llm.anthropic_client import AnthropicLLMClient, PhanHoiBiCat, PhanHoiRong
from vi_research_agent.llm.base import LLMClient, LLMMessage
from vi_research_agent.llm.nhat_ky import NhatKyBoNho


class _Stream:
    def __init__(self, msg):
        self.msg = msg

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def get_final_message(self):
        return self.msg


class _Messages:
    """``phan_hoi``: danh sách (text, stop_reason, token_out) trả lần lượt."""

    def __init__(self, phan_hoi):
        self.phan_hoi = list(phan_hoi)
        self.calls = []

    def stream(self, **kw):
        self.calls.append(kw)
        text, ly_do, out = self.phan_hoi.pop(0)
        content = [SimpleNamespace(type="thinking", thinking="...")]
        if text:
            content.append(SimpleNamespace(type="text", text=text))
        return _Stream(SimpleNamespace(
            content=content, stop_reason=ly_do,
            usage=SimpleNamespace(input_tokens=3, output_tokens=out),
        ))

    def create(self, **kw):  # pragma: no cover — client không được gọi đường này nữa
        raise AssertionError("phải dùng streaming")


def _client(phan_hoi, **kw):
    c = AnthropicLLMClient.__new__(AnthropicLLMClient)
    LLMClient.__init__(c, model="claude-sonnet-5", temperature=0.2)
    c.max_tokens_mac_dinh = kw.get("max_tokens", 8192)
    c.thinking = kw.get("thinking")
    c.effort = kw.get("effort")
    c._messages = _Messages(phan_hoi)
    c._client = SimpleNamespace(messages=c._messages)
    c._retryable_exceptions = ()
    return c


_MSG = [LLMMessage(role="user", content="x")]


def test_khong_gui_temperature_va_dung_streaming():
    """SDK 1.x bỏ temperature khỏi messages.create() (gặp thật 17/10/2026)."""
    c = _client([("ok", "end_turn", 1)])
    assert c.complete(_MSG, system="s") == "ok"
    kw = c._messages.calls[0]
    assert "temperature" not in kw and "top_p" not in kw
    assert kw["max_tokens"] == 8192 and "thinking" not in kw


def test_cau_hinh_thinking_va_effort_duoc_gui_di():
    c = _client([("ok", "end_turn", 1)], thinking="disabled", effort="low")
    c.complete(_MSG)
    kw = c._messages.calls[0]
    assert kw["thinking"] == {"type": "disabled"}
    assert kw["output_config"] == {"effort": "low"}


def test_noi_goi_truyen_max_tokens_thi_thang_mac_dinh():
    c = _client([("ok", "end_turn", 1)])
    c.complete(_MSG, max_tokens=100)
    assert c._messages.calls[0]["max_tokens"] == 100


def test_het_tran_khong_co_chu_thi_thu_lai_voi_tran_gap_doi():
    """Tái hiện lượt báo cáo 17/10/2026: 8192/8192 token, 0 ký tự chữ."""
    c = _client([("", "max_tokens", 8192), ('{"a": 1}', "end_turn", 9000)])
    nk = NhatKyBoNho()
    c.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r", provider="anthropic")
    assert c.complete_json(_MSG) == {"a": 1}
    assert [k["max_tokens"] for k in c._messages.calls] == [8192, 16384]
    # Cả hai lượt đều vào nhật ký, kèm stop_reason để soi lại về sau.
    assert [b["stop_reason"] for b in nk.ban_ghi] == ["max_tokens", "end_turn"]


def test_van_rong_sau_khi_thu_lai_thi_bao_loi_ro_nghia():
    c = _client([("", "max_tokens", 8192), ("", "max_tokens", 16384)])
    nk = NhatKyBoNho()
    c.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r", provider="anthropic")
    with pytest.raises(PhanHoiRong, match="thinking: disabled"):
        c.complete_json(_MSG)
    # Lỗi nổi lên nhưng CẢ HAI lượt đã tốn tiền vẫn phải có trong nhật ký.
    assert [(b["max_tokens"], b["parsed_ok"]) for b in nk.ban_ghi] == [(8192, False), (16384, False)]


def test_rong_khong_phai_vi_het_tran_thi_khong_thu_lai():
    c = _client([("", "end_turn", 0)])
    with pytest.raises(PhanHoiRong, match="stop_reason=end_turn"):
        c.complete(_MSG)
    assert len(c._messages.calls) == 1


def test_phan_hoi_rong_la_value_error_de_buoc_3_bo_qua_nguon():
    assert issubclass(PhanHoiRong, ValueError)



def test_phan_hoi_bi_cat_bao_loi_ro_va_khong_thu_lai():
    """Tái hiện báo cáo một lượt 17/10/2026: 32000/32000 token, JSON đứt giữa
    chừng. Trước đây nơi gọi chỉ thấy JSONDecodeError ở ký tự 0."""
    c = _client([('{"statements": [{"claim_id": "c1", "text_vi": "đứt', "max_tokens", 32000)], max_tokens=32000)
    nk = NhatKyBoNho()
    c.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r", provider="anthropic")
    with pytest.raises(PhanHoiBiCat, match="max_tokens=32000"):
        c.complete_json(_MSG)
    assert len(c._messages.calls) == 1, "không tự thử lại lượt đắt"
    assert nk.ban_ghi[0]["stop_reason"] == "max_tokens" and nk.ban_ghi[0]["response_raw"].startswith('{"statements"')
