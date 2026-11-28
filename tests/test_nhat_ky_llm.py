"""Test nhật ký gọi mô hình.

Thứ phải pin chặt nhất không phải "có ghi hay không" mà là **hai trường hợp
hỏng**: JSON không parse được, và API ném lỗi. Đó đúng là lúc cần chuỗi thô,
và cũng là lúc dễ mất nó nhất nếu móc ghi đặt sai lớp.

Trường thứ ba: tên trường trong JSONL phải khớp thứ ``db/importer.py`` đọc.
Hai bên lệch tên thì mọi thứ vẫn "chạy" và DB vẫn nhận hàng, chỉ là cột nào
cũng NULL — lỗi kiểu đó chỉ lộ ra khi ngồi viết chương kết quả.
"""
from __future__ import annotations

import json
from typing import Any, Optional

import pytest
from sqlalchemy import select

from vi_research_agent.db import models as m
from vi_research_agent.db import session_scope, tao_bang
from vi_research_agent.db.importer import nap_llm_jsonl
from vi_research_agent.db.session import make_engine
from vi_research_agent.llm.base import LLMClient, LLMMessage
from vi_research_agent.llm.nhat_ky import NhatKyBoNho, NhatKyLLM, boi_canh


class ClientKichBan(LLMClient):
    """Client trả theo kịch bản: chuỗi thì trả, Exception thì ném."""

    def __init__(self, kich_ban: list[Any]) -> None:
        super().__init__(model="mo-hinh-gia", temperature=0.3)
        self.kich_ban = list(kich_ban)
        self.da_goi: list[tuple[list[LLMMessage], Optional[str]]] = []

    def complete(
        self,
        messages: list[LLMMessage],
        *,
        system: Optional[str] = None,
        max_tokens: int = 4096,
    ) -> str:
        self.da_goi.append((messages, system))
        ket_qua = self.kich_ban.pop(0)

        def goi() -> tuple[str, dict[str, Any]]:
            if isinstance(ket_qua, Exception):
                raise ket_qua
            return ket_qua, {"token_in": 11, "token_out": 22}

        return self._ghi_luot_goi(
            goi, messages=messages, system=system, max_tokens=max_tokens
        )


def _tin_nhan() -> list[LLMMessage]:
    return [LLMMessage(role="user", content="Tỉ lệ bao phủ là bao nhiêu?")]


def test_khong_gan_nhat_ky_thi_khong_ghi_gi():
    """Nhật ký là lựa chọn của nơi gọi: mặc định tác tử không ghi gì."""
    client = ClientKichBan(['{"a": 1}'])
    assert client.complete_json(_tin_nhan()) == {"a": 1}


def test_ghi_prompt_va_phan_hoi_tho():
    nk = NhatKyBoNho()
    client = ClientKichBan(['{"a": 1}'])
    client.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r1", provider="anthropic")

    client.complete_json(_tin_nhan(), system="Bạn là trợ lý.")

    (rec,) = nk.ban_ghi
    assert rec["response_raw"] == '{"a": 1}'
    assert rec["messages"][0]["content"] == "Tỉ lệ bao phủ là bao nhiêu?"
    assert rec["system_prompt"].startswith("Bạn là trợ lý.")
    # Chỉ dẫn "chỉ trả JSON" phải nằm trong prompt đã ghi, không phải bản
    # trước khi thêm: chương kết quả cần đúng prompt đã gửi đi.
    assert "JSON" in rec["system_prompt"]
    assert rec["parsed_ok"] is True
    assert (rec["vai_tro"], rec["provider"], rec["model"]) == (
        "report_llm",
        "anthropic",
        "mo-hinh-gia",
    )
    assert rec["token_in"] == 11 and rec["token_out"] == 22
    assert rec["latency_ms"] >= 0
    assert rec["id"].startswith("r1-l")


def test_json_hong_van_giu_chuoi_tho():
    """Trường hợp cần nhật ký nhất: model trả văn bản không parse được."""
    nk = NhatKyBoNho()
    client = ClientKichBan(["Xin lỗi, tôi không thể trả JSON."])
    client.gan_nhat_ky(nk, vai_tro="scoring_llm", run_id="r1")

    with pytest.raises(Exception):
        client.complete_json(_tin_nhan())

    (rec,) = nk.ban_ghi
    assert rec["parsed_ok"] is False
    assert rec["response_raw"] == "Xin lỗi, tôi không thể trả JSON."


def test_loi_api_duoc_ghi_va_van_nem_tiep():
    nk = NhatKyBoNho()
    client = ClientKichBan([RuntimeError("429 quá tải")])
    client.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r1")

    with pytest.raises(RuntimeError):
        client.complete(_tin_nhan())

    (rec,) = nk.ban_ghi
    assert "429 quá tải" in rec["error"]
    assert "response_raw" not in rec


def test_boi_canh_gan_so_buoc_va_nhanh_ke_hoach():
    nk = NhatKyBoNho()
    client = ClientKichBan(["xong", "xong"])
    client.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r1")

    with boi_canh(buoc=3):
        client.complete(_tin_nhan())
        with boi_canh(sub_query_id="sq2"):
            client.complete(_tin_nhan())

    assert [r.get("buoc") for r in nk.ban_ghi] == [3, 3]
    assert [r.get("sub_query_id") for r in nk.ban_ghi] == [None, "sq2"]


def test_ghi_theo_dong_ngay_lap_tuc(tmp_path):
    """Ghi từng dòng, không gom tới cuối: lần chạy vỡ giữa chừng vẫn còn dấu."""
    nk = NhatKyLLM.cho_run(tmp_path, "r1")
    client = ClientKichBan(["a", RuntimeError("vỡ")])
    client.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r1")

    client.complete(_tin_nhan())
    with pytest.raises(RuntimeError):
        client.complete(_tin_nhan())

    dong = (tmp_path / "r1.llm.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(dong) == 2
    assert json.loads(dong[0])["response_raw"] == "a"
    assert "vỡ" in json.loads(dong[1])["error"]


def test_jsonl_nap_duoc_vao_db_khong_mat_truong(tmp_path):
    """Tên trường của bên ghi và bên nạp phải khớp — nếu lệch thì cột NULL."""
    nk = NhatKyLLM.cho_run(tmp_path, "r1")
    client = ClientKichBan(['{"a": 1}'])
    client.gan_nhat_ky(nk, vai_tro="report_llm", run_id="r1", provider="anthropic")
    with boi_canh(buoc=6):
        client.complete_json(_tin_nhan(), system="hệ thống")

    eng = make_engine(f"sqlite:///{tmp_path / 'test.db'}")
    tao_bang(eng)
    with session_scope(eng) as s:
        s.add(m.Run(run_id="r1", query="q"))
        s.flush()
        assert nap_llm_jsonl(s, "r1", tmp_path / "r1.llm.jsonl") == 1
    with session_scope(eng) as s:
        row = s.execute(select(m.LlmCall)).scalar_one()
        assert row.buoc == 6
        assert row.vai_tro == "report_llm"
        assert row.provider == "anthropic"
        assert row.model == "mo-hinh-gia"
        assert row.parsed_ok is True
        assert row.response_raw == '{"a": 1}'
        assert row.system_prompt.startswith("hệ thống")
        assert row.messages[0]["content"] == "Tỉ lệ bao phủ là bao nhiêu?"
        assert row.token_in == 11 and row.token_out == 22
        assert row.at is not None
