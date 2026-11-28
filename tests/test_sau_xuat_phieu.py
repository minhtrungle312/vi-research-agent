"""13/11/2026: đọc phiếu Excel, metric bền với mất cân bằng lớp, TN4 offline,
trọng số nhúng co giãn (L2), chạy đủ vòng khi phát lại."""
import pytest

from vi_research_agent.danh_gia import tn2
from vi_research_agent.danh_gia.tn4_mo_phong import TrangThaiVong, quyet_dinh_dung
from vi_research_agent.evidence.dependency_graph import _trong_so


def test_prf_mcc_va_lop_doc_lap():
    y = [True] * 8 + [False] * 2
    hang = tn2._prf(y, [True] * 10)
    assert hang["f1"] > 0.8 and hang["mcc"] == 0.0 and hang["f1_doc_lap"] == 0.0 and hang["bal_acc"] == 0.5
    hoan_hao = tn2._prf(y, y)
    assert hoan_hao["mcc"] == pytest.approx(1.0) and hoan_hao["f1_doc_lap"] == pytest.approx(1.0)


def test_doc_phieu_excel(tmp_path):
    openpyxl = pytest.importorskip("openpyxl")
    from vi_research_agent.danh_gia.doc_phieu import doc_trang

    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "TN2_cap_nguon"
    ws.append(["cap_id", "Tập (dev/test)", "NHÃN NGƯỜI 1 (D0–D4)", "NHÃN NGƯỜI 2 (D0–D4)", "Gợi ý nhãn", "NHÃN CHỐT"])
    ws.append(["a1", "dev", "D2", "d1", "D2", "D1"]); ws.append([None] * 6)
    p = tmp_path / "p.xlsx"; wb.save(p)
    r = doc_trang(p, "TN2_cap_nguon")
    assert len(r) == 1 and r[0]["nhan_nguoi_1"] == "D2" and r[0]["tap"] == "dev" and r[0]["nhan_chot"] == "D1"
    nhan = tn2.doc_nhan([p])
    assert nhan["a1"]["nhan"] == "D1" and nhan["a1"]["nhan_1_goc"] == "D2" and nhan["a1"]["nhan_2"] == "D1"


def _v(r, do_phu, thieu=1, lq=0.8):
    return TrangThaiVong(r, 0, 0, 0, do_phu, 0, 0, 0, 1, thieu, lq, 0, 0)


def test_quyet_dinh_dung():
    vong = [_v(1, 0.30), _v(2, 0.40, thieu=0), _v(3, 0.42, lq=0.4)]
    d = quyet_dinh_dung(vong, nguong_bao_hoa=0.05, nguong_lien_quan=0.5)
    assert d == {"co_dinh_1": 1, "co_dinh_2": 2, "co_dinh_3": 3, "du_nguon": 2, "lien_quan": 3, "bao_hoa_eec": 3,
                 "eec_nhanh_nguon": 2}
    assert quyet_dinh_dung(vong[:2], nguong_bao_hoa=0.2, nguong_lien_quan=0.5)["bao_hoa_eec"] == 2


def test_trong_so_co_gian_lien_tuc_tai_nguong():
    assert _trong_so(0.91, 0.9, False) == 0.91
    assert _trong_so(0.9, 0.9, True) == 0.0 and _trong_so(1.0, 0.9, True) == 1.0
    assert _trong_so(0.95, 0.9, True) == pytest.approx(0.5)


def test_ghi_du_vong_khi_phat_lai_qua_env(monkeypatch):
    from vi_research_agent.config import load_config

    # Script chạy bù đặt sẵn biến này trước pytest — xoá để kiểm giá trị mặc định.
    monkeypatch.delenv("VIRA_GHI_DU_VONG_KHI_PHAT_LAI", raising=False)
    load_config.cache_clear()
    assert load_config().workflow_limits.ghi_du_vong_khi_phat_lai is False
    assert load_config().evidence_merging.trong_so_nhung == "cosine_tho"
    monkeypatch.setenv("VIRA_GHI_DU_VONG_KHI_PHAT_LAI", "true")
    load_config.cache_clear()
    assert load_config().workflow_limits.ghi_du_vong_khi_phat_lai is True
    load_config.cache_clear()


def test_so_bang_chu_tieng_anh_trong_kho_trich_dan():
    from vi_research_agent.report.verify import _kho_so_cua_trich_dan

    kho = _kho_so_cua_trich_dan(["the nine-day Tet holiday; a five-year grace period; abolished for eight crimes; someone"])
    assert {"9", "5", "8"} <= kho and "1" not in kho
