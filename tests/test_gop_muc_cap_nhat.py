"""report.tach_muc_cap_nhat (15/11/2026)."""
from vi_research_agent.export.markdown import _khoi_bat_dong
from vi_research_agent.models.schemas import BilingualReport, EvidenceConflict

CF = [EvidenceConflict(evidence_id_a="a", evidence_id_b="b", loai="so_lieu", mo_ta="6,4% so với 7,8%"),
      EvidenceConflict(evidence_id_a="c", evidence_id_b="d", loai="cap_nhat", mo_ta="dự kiến 1/1 so với chính thức 1/7", ben_moi_hon="b")]


def _md(tach_bao_cao, tach_cfg=None):
    r = BilingualReport(query="q", conflicts=CF, tach_muc_cap_nhat=tach_bao_cao)
    return "\n".join(_khoi_bat_dong(r, {"a": "A", "b": "B", "c": "C", "d": "D"}, {}, tach_cfg))


def test_mac_dinh_va_run_cu_tach_muc_rieng():
    for t in (None, True):
        m = _md(t)
        assert "## Thông tin đã thay đổi theo thời gian" in m and "## Các điểm nguồn không thống nhất" in m


def test_gop_mot_muc_van_ghi_loai_va_ben_moi_hon():
    m = _md(False)
    assert "Thông tin đã thay đổi theo thời gian" not in m and m.count("## ") == 1
    assert "thông tin đã cập nhật" in m and "(mới hơn)" in m and "(cũ hơn)" in m


def test_config_thang_co_tren_bao_cao():
    assert "Thông tin đã thay đổi" not in _md(True, False)


def test_mac_dinh_pydantic_la_cu():
    from vi_research_agent.config import ConflictDetectionConfig, ReportConfig
    assert ReportConfig().tach_muc_cap_nhat is True and ConflictDetectionConfig().kiem_pham_vi is False
