"""scripts/chay_lai_bat_dong.py: chạy bù phát hiện bất đồng từ run đã lưu."""
import importlib.util
import json
from pathlib import Path

from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import BilingualReport, PipelineState

GOC = Path(__file__).resolve().parents[1]


def _mod():
    spec = importlib.util.spec_from_file_location("chay_lai_bat_dong", GOC / "scripts" / "chay_lai_bat_dong.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _run(tmp_path, rid, loi):
    st = PipelineState()
    st.report = BilingualReport(query="q", loi_kiem_bat_dong=loi)
    p = tmp_path / "runs" / f"{rid}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"run_id": rid, "state": st.model_dump(mode="json")}, ensure_ascii=False), encoding="utf-8")
    return p


def test_chi_bu_run_con_loi_va_giu_ban_cu(tmp_path, monkeypatch):
    m = _mod()
    runs = tmp_path / "runs"
    _run(tmp_path, "r-loi", "RateLimitError: exceeded your current quota")
    _run(tmp_path, "r-ok", None)
    can = m.tim_run_can_bu(runs, None, ["r-loi", "r-ok"])
    assert [r for r, _ in can] == ["r-loi"]

    monkeypatch.setattr("vi_research_agent.evidence.conflict.phat_hien_bat_dong", lambda *a, **k: [])
    md = tmp_path / "bao_cao.md"
    assert m.chay_bu_mot_run("r-loi", md, runs, load_config(), llm=None) == 0
    R = json.loads((runs / "r-loi.json").read_text(encoding="utf-8"))
    assert R["state"]["report"]["loi_kiem_bat_dong"] is None
    assert R["state"]["bat_dong_chay_bu"]["loi_truoc_do"].startswith("RateLimitError")
    assert (runs / "r-loi.json.truoc_bat_dong").exists() and md.exists()
    assert m.tim_run_can_bu(runs, None, ["r-loi"]) == [], "chạy lại thì không bù lần nữa"


def test_dung_ngay_khi_het_han_muc(tmp_path, monkeypatch):
    m = _mod()
    _run(tmp_path, "r1", "loi")
    _run(tmp_path, "r2", "loi")
    goi = []

    def _het(*a, **k):
        goi.append(1)
        raise RuntimeError("429 Quota exceeded for metric … per day")

    monkeypatch.setattr("vi_research_agent.evidence.conflict.phat_hien_bat_dong", _het)
    monkeypatch.setattr("vi_research_agent.llm.factory.get_scoring_llm", lambda: object())
    assert m.main(["--run", "r1", "r2", "--runs-dir", str(tmp_path / "runs")]) == 3
    assert len(goi) == 1



def test_tat_ca_chay_lai_moi_run_tru_run_da_dung_phien_ban(tmp_path, monkeypatch):
    m = _mod()
    runs = tmp_path / "runs"
    _run(tmp_path, "r1", None)
    _run(tmp_path, "r2", None)
    cfg = load_config(); pb = m.phien_ban_bat_dong(cfg)
    assert [r for r, _ in m.tim_run_can_bu(runs, None, ["r1", "r2"])] == [], "mặc định chỉ bù run lỗi"
    assert [r for r, _ in m.tim_run_can_bu(runs, None, ["r1", "r2"], tat_ca=True, phien_ban=pb)] == ["r1", "r2"]
    monkeypatch.setattr("vi_research_agent.evidence.conflict.phat_hien_bat_dong", lambda *a, **k: [])
    m.chay_bu_mot_run("r1", None, runs, cfg, llm=None)
    import json as _j
    assert _j.loads((runs / "r1.json").read_text(encoding="utf-8"))["state"]["bat_dong_chay_bu"]["phien_ban"] == pb
    assert [r for r, _ in m.tim_run_can_bu(runs, None, ["r1", "r2"], tat_ca=True, phien_ban=pb)] == ["r2"]
