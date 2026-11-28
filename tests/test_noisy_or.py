"""Gộp tín hiệu phụ thuộc: max (mặc định) và noisy-OR (Đóng góp 1, tuỳ chọn)."""
import pytest

from vi_research_agent.config import EvidenceMergingConfig
from vi_research_agent.evidence.dependency_graph import build_dependency_graph, gop_trong_so
from vi_research_agent.models.schemas import DependencyEdge, DependencySignal, ExtractedEvidence, Source

ND = DependencySignal.NEAR_DUPLICATE_SAME_LANGUAGE
CS = DependencySignal.COMMON_SOURCE


def _e(a, b, s, w):
    return DependencyEdge(source_a=a, source_b=b, signal=s, weight=w, detail="")


def test_max_la_mac_dinh_va_giu_hanh_vi_cu():
    assert gop_trong_so([_e("x", "y", ND, 0.6), _e("y", "x", CS, 0.9)]) == {("x", "y"): 0.9}


def test_noisy_or_cong_don_giua_tin_hieu():
    w = gop_trong_so([_e("x", "y", ND, 0.6), _e("x", "y", CS, 0.5)], cach="noisy_or")
    assert w[("x", "y")] == pytest.approx(1 - 0.4 * 0.5)


def test_noisy_or_khong_cong_hai_lan_cung_mot_tin_hieu():
    w = gop_trong_so([_e("x", "y", ND, 0.6), _e("x", "y", ND, 0.5)], cach="noisy_or")
    assert w[("x", "y")] == pytest.approx(0.6)


def test_noisy_or_he_so_alpha():
    w = gop_trong_so(
        [_e("x", "y", ND, 0.8), _e("x", "y", CS, 0.5)],
        cach="noisy_or",
        he_so={CS.value: 0.0},
    )
    assert w[("x", "y")] == pytest.approx(0.8), "alpha=0 tắt hẳn đóng góp của tín hiệu"


def test_build_dung_cach_gop_trong_config():
    """Hai bằng chứng cùng một quote dài → nhiều tín hiệu cùng bắt; noisy-OR ≥ max."""
    q = "Xuất khẩu thép sang EU giảm 8,18% trong quý đầu năm theo số liệu của hải quan."
    nguon = [Source(id="s1", url="https://a.vn/x", raw_text=q), Source(id="s2", url="https://b.vn/y", raw_text=q)]
    ev = [
        ExtractedEvidence(id="e1", source_id="s1", claim_id="c", quote=q, embedding=[1.0, 0.0]),
        ExtractedEvidence(id="e2", source_id="s2", claim_id="c", quote=q, embedding=[1.0, 0.0]),
    ]
    g_max, canh = build_dependency_graph(ev, nguon, EvidenceMergingConfig())
    g_or, _ = build_dependency_graph(ev, nguon, EvidenceMergingConfig(ket_hop_tin_hieu="noisy_or"))
    assert canh, "phải có ít nhất một tín hiệu"
    assert g_or["e1"]["e2"]["weight"] >= g_max["e1"]["e2"]["weight"]
