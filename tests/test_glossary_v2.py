"""Bảng thuật ngữ lĩnh vực v2 + cách khớp v2 (14/11/2026)."""
import json
from pathlib import Path

import pytest

from vi_research_agent.terminology.glossary import Glossary, load_glossary

ROOT = Path(__file__).resolve().parents[1]
GP = ROOT / "data/glossary/vi_en_academic_terms.json"
CAU = "Mở rộng thị trường quốc tế và đổi mới sáng tạo theo Điều 5, cải cách điều kiện kinh doanh; điểm a khoản 2"


def _ds(g, t=CAU):
    return [m["vi"] for m in g.thuat_ngu_linh_vuc_trong(t, 10 ** 6)]


def test_v1_giu_nguyen_hanh_vi_cu():
    g = load_glossary(GP)
    assert g.khop == "cu" and "trường quốc tế" in _ds(g) and "đổi mới" in _ds(g)


def test_v2_cum_dai_nhat_va_dieu_khoan_co_so_hieu():
    g = load_glossary(GP, linh_vuc_path=GP.parent / "thuat_ngu_linh_vuc_v2.json", khop="v2")
    ds = _ds(g)
    assert "thị trường quốc tế" in ds and "trường quốc tế" not in ds
    assert "đổi mới sáng tạo" in ds and "đổi mới" not in ds
    assert "Điều" not in _ds(g, "cải cách điều kiện kinh doanh")
    assert {"Điều", "Điểm", "Khoản"} <= set(ds)
    khoi = g.as_prompt_block(CAU)
    assert "đổi mới sáng tạo = innovation" in khoi and "thị trường quốc tế = international market" in khoi


def test_v2_sua_muc_sai_va_giu_gia_tri_cu():
    v2 = {m["vi"]: m for m in json.loads((GP.parent / "thuat_ngu_linh_vuc_v2.json").read_text(encoding="utf-8"))["muc"]}
    assert v2["Giảm phát"]["en"] == "Deflation" and v2["Giảm phát"]["sua_v2"]["en_cu"] == "Inflation"
    assert v2["Luật hình sự"]["en"] == "Criminal law" and v2["Tòa dân sự"]["en"] == "Civil court"
    assert v2["đối tượng"]["dung_trong_prompt"] is False
    v1 = {m["vi"]: m for m in json.loads((GP.parent / "thuat_ngu_linh_vuc.json").read_text(encoding="utf-8"))["muc"]}
    assert v1["Giảm phát"]["en"] == "Inflation"  # bản v1 không bị sửa


def test_khop_khong_hop_le():
    with pytest.raises(ValueError):
        Glossary(khop="x")


def test_mac_dinh_config_la_cu():
    from vi_research_agent.config import ReportConfig
    rc = ReportConfig()
    assert rc.glossary_linh_vuc == "thuat_ngu_linh_vuc.json" and rc.glossary_khop == "cu"
