"""Test cho scripts/preflight.py.

Điều đáng pin không phải "script chạy được" mà là **phân mức đúng**: thiếu
khoá API phải là CHẶN (pipeline sẽ hỏng giữa chừng và mất tiền API đã tiêu),
còn thiếu cache mô hình nhúng chỉ là CẢNH BÁO (chạy được, chỉ chậm). Đảo hai
mức này thì script hoặc chặn oan, hoặc để người dùng chạy vào chỗ hỏng.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

GOC = Path(__file__).resolve().parents[1]


def _nap_preflight():
    spec = importlib.util.spec_from_file_location(
        "preflight_script", GOC / "scripts/preflight.py"
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules["preflight_script"] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture()
def pf():
    return _nap_preflight()


def test_thieu_khoa_api_la_muc_chan(pf, monkeypatch: pytest.MonkeyPatch) -> None:
    for ten in ("TAVILY_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(ten, raising=False)
    kq = pf.KetQua()
    pf._kiem_khoa(kq)

    assert kq.co_chan
    assert any("TAVILY_API_KEY" in msg for muc, msg in kq.van_de if muc == pf.CHAN)


def test_co_du_khoa_thi_khong_chan(pf, monkeypatch: pytest.MonkeyPatch) -> None:
    # DASHSCOPE_API_KEY: từ 08/11/2026 mặc định bóc tách bằng qwen_max.
    for ten in ("TAVILY_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY", "DASHSCOPE_API_KEY"):
        monkeypatch.setenv(ten, "gia-lap-khong-dung-that")
    kq = pf.KetQua()
    pf._kiem_khoa(kq)

    assert not kq.co_chan


def test_thieu_cache_mo_hinh_chi_la_canh_bao(
    pf, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Thiếu cache thì chạy vẫn xong, chỉ tải 2.2 GB giữa chừng — chặn ở đây
    là chặn oan."""
    monkeypatch.setenv("HF_HOME", str(tmp_path / "trong"))
    kq = pf.KetQua()
    pf._kiem_mo_hinh_nhung(kq)

    assert kq.van_de and not kq.co_chan
    assert all(muc == pf.CANH_BAO for muc, _ in kq.van_de)


def test_khong_ghi_duoc_runs_la_muc_chan(pf, monkeypatch: pytest.MonkeyPatch) -> None:
    """``runs/`` không ghi được nghĩa là lần chạy xong vẫn mất log — mất luôn
    dữ liệu để chạy ablation về sau."""
    monkeypatch.setattr(pf, "GOC", Path("/khong/ton/tai/o/dau/ca"))
    kq = pf.KetQua()
    pf._kiem_duong_dan(kq)

    assert kq.co_chan


def test_bao_cao_gom_moi_van_de_thay_vi_dung_o_cai_dau_tien(
    pf, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Lý do tồn tại của script: báo một lượt. Nếu nó dừng ở vấn đề đầu tiên
    thì người dùng phải chạy lại nhiều vòng."""
    for ten in ("TAVILY_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY"):
        monkeypatch.delenv(ten, raising=False)
    kq = pf.KetQua()
    pf._kiem_khoa(kq)

    assert len([m for m, _ in kq.van_de if m == pf.CHAN]) >= 2


def test_cho_giu_cho_model_la_van_de_chan(monkeypatch):
    """llm.*.model = REPLACE_ME... phải là vấn đề CHẶN — nếu preflight không
    bắt, lượt chạy chỉ vỡ ở bước chấm điểm, sau khi đã trả phí cho cả lượt
    tìm kiếm và viết báo cáo.

    Tự dựng config có chỗ giữ chỗ thay vì dựa vào config/default.yaml: config
    thật đã điền id mô hình, nên dựa vào nó thì test kiểm sai thứ."""
    import vi_research_agent.config as cfg_mod

    pf = _nap_preflight()
    cfg_mod.load_config.cache_clear()
    gia = cfg_mod.load_config().model_copy(deep=True)
    gia.llm.scoring.model = "REPLACE_ME_PIN_EXACT_MODEL_VERSION"
    monkeypatch.setattr(cfg_mod, "load_config", lambda: gia)
    kq = pf.KetQua()
    pf._kiem_ghim_model(kq)

    chan = [m for muc, m in kq.van_de if muc == pf.CHAN]
    assert any("llm.scoring.model" in m and "giữ chỗ" in m for m in chan), kq.van_de


def test_config_mac_dinh_khong_con_cho_giu_cho():
    pf = _nap_preflight()
    kq = pf.KetQua()
    pf._kiem_ghim_model(kq)
    assert not [m for muc, m in kq.van_de if muc == pf.CHAN], kq.van_de


def test_model_da_ghim_thi_khong_bao(monkeypatch):
    pf = _nap_preflight()
    from vi_research_agent import config as cfg_mod

    goc = cfg_mod.load_config()
    goc.llm.scoring.model = "gpt-4o-2024-11-20"
    monkeypatch.setattr(cfg_mod, "load_config", lambda *a, **k: goc)
    kq = pf.KetQua()
    pf._kiem_ghim_model(kq)

    assert not [m for muc, m in kq.van_de if muc == pf.CHAN]
