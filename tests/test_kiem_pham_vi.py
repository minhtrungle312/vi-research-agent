"""Lượt kiểm phạm vi trên các cặp bị gọi là mâu thuẫn (11/11/2026)."""
import json

import pytest
from fakes import FakeLLMClient

from vi_research_agent.evidence.conflict import kiem_pham_vi
from vi_research_agent.models.schemas import EvidenceConflict, ExtractedEvidence, Source


def _du_lieu():
    srcs = [Source(id="s1", url="https://a.vn"), Source(id="s2", url="https://b.vn")]
    ev = [ExtractedEvidence(id=f"e{i}", claim_id="c", source_id="s1" if i % 2 else "s2", quote=f"trích {i}") for i in range(8)]
    cf = [
        EvidenceConflict(id="k1", evidence_id_a="e0", evidence_id_b="e1", loai="so_lieu"),
        EvidenceConflict(id="k2", evidence_id_a="e2", evidence_id_b="e3", loai="thoi_diem"),
        EvidenceConflict(id="k3", evidence_id_a="e4", evidence_id_b="e5", loai="cap_nhat"),
        EvidenceConflict(id="k4", evidence_id_a="e6", evidence_id_b="e7", loai="ket_luan"),
    ]
    return cf, ev, srcs


def test_phan_loai_giu_loai_doi_cap_nhat():
    cf, ev, srcs = _du_lieu()
    llm = FakeLLMClient(json_responses=[{"ket_qua": [
        {"pair_id": "p0", "ket_luan": "khac_pham_vi", "ly_do": "công suất thiết kế vs hiện đạt"},
        {"pair_id": "p1", "ket_luan": "cap_nhat", "moi_hon": "B"},
        {"pair_id": "p2", "ket_luan": "mau_thuan"},
    ]}])
    tk = {}
    giu, loai = kiem_pham_vi(cf, ev, srcs, llm, thong_ke=tk)
    assert [c.id for c in giu] == ["k2", "k3", "k4"] and [c.id for c in loai] == ["k1"]
    k2 = next(c for c in giu if c.id == "k2")
    assert k2.loai == "cap_nhat" and k2.ben_moi_hon == "b"
    assert loai[0].ly_do_kiem.startswith("công suất")
    assert "k3" not in llm.calls[0]["messages"][0].content and len(llm.calls) == 1, "cap_nhat sẵn không kiểm lại"
    assert "trích 4" not in llm.calls[0]["messages"][0].content
    assert tk["so_cap_kiem"] == 3 and tk["so_khac_pham_vi"] == 1 and tk["so_mau_thuan"] == 1


def test_luot_hong_thi_giu_cap_chua_kiem():
    cf, ev, srcs = _du_lieu()

    def _hong(_m, _s):
        raise ValueError("JSON hỏng")

    giu, loai = kiem_pham_vi(cf, ev, srcs, FakeLLMClient(json_responses=[_hong]))
    assert loai == [] and len(giu) == 4
    assert {c.kiem_pham_vi for c in giu if c.loai != "cap_nhat"} == {"chua_kiem"}


def test_ket_luan_la_thi_giu_chua_kiem():
    cf, ev, srcs = _du_lieu()
    giu, loai = kiem_pham_vi(cf[:1], ev, srcs, FakeLLMClient(json_responses=[{"ket_qua": [{"pair_id": "p0", "ket_luan": "??"}]}]))
    assert loai == [] and giu[0].kiem_pham_vi == "chua_kiem"


def test_chia_luot():
    cf, ev, srcs = _du_lieu()
    llm = FakeLLMClient(json_responses=[{"ket_qua": []}, {"ket_qua": []}])
    kiem_pham_vi(cf, ev, srcs, llm, so_cap_moi_luot=2)
    assert len(llm.calls) == 2


def test_het_han_muc_thi_nem():
    cf, ev, srcs = _du_lieu()

    def _quota(_m, _s):
        raise RuntimeError("429 You exceeded your current quota")

    with pytest.raises(RuntimeError):
        kiem_pham_vi(cf, ev, srcs, FakeLLMClient(json_responses=[_quota]))


def test_orchestrator_bat_tat(monkeypatch):
    import test_orchestrator_integration as ti
    import vi_research_agent.pipeline.orchestrator as orc

    cf, _, _ = _du_lieu()
    monkeypatch.setattr(orc, "phat_hien_bat_dong", lambda *a, **k: [c.model_copy() for c in cf[:2]])
    monkeypatch.setattr("vi_research_agent.pipeline.step3_extraction.segment_words", lambda text, segmenter: text.split())
    goi = {}

    def _kpv(conflicts, evidence, sources, llm, **k):
        goi["llm"] = llm
        return conflicts[:1], conflicts[1:]

    monkeypatch.setattr(orc, "kiem_pham_vi", _kpv)
    agent = ti._agent_chay_duoc()
    agent.config.conflict_detection.enabled = True
    agent.config.conflict_detection.kiem_pham_vi = True
    agent.config.conflict_detection.kiem_pham_vi_llm = "report"
    st = agent.run("Câu hỏi")
    assert [c.id for c in st.conflicts] == ["k1"] and [c.id for c in st.bat_dong_bi_loai] == ["k2"]
    assert goi["llm"] is agent.report_llm
    agent = ti._agent_chay_duoc()
    agent.config.conflict_detection.enabled = True
    agent.config.conflict_detection.kiem_pham_vi = False
    goi.clear()
    st = agent.run("Câu hỏi")
    assert len(st.conflicts) == 2 and goi == {}


def test_script_chi_kiem_pham_vi(tmp_path, monkeypatch):
    import importlib.util
    from pathlib import Path

    from vi_research_agent.config import load_config
    from vi_research_agent.models.schemas import BilingualReport, PipelineState

    spec = importlib.util.spec_from_file_location("clbd", Path(__file__).resolve().parents[1] / "scripts" / "chay_lai_bat_dong.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    cf, ev, srcs = _du_lieu()
    st = PipelineState(evidence=ev, sources=srcs, conflicts=cf, report=BilingualReport(query="q", conflicts=cf))
    (tmp_path / "r1.json").write_text(json.dumps({"state": st.model_dump(mode="json")}, ensure_ascii=False), encoding="utf-8")
    cfg = load_config().model_copy(deep=True)
    cfg.conflict_detection.kiem_pham_vi = True

    def _cam(*a, **k):
        raise AssertionError("không được phân xử lại")

    monkeypatch.setattr("vi_research_agent.evidence.conflict.phat_hien_bat_dong", _cam)
    kpv = FakeLLMClient(json_responses=[{"ket_qua": [{"pair_id": "p0", "ket_luan": "khac_pham_vi"},
                                                      {"pair_id": "p1", "ket_luan": "mau_thuan"},
                                                      {"pair_id": "p2", "ket_luan": "chi_tiet"}]}])
    n = m.chay_bu_mot_run("r1", None, tmp_path, cfg, llm=None, kpv_llm=kpv, chi_kpv=True)
    R = json.loads((tmp_path / "r1.json").read_text(encoding="utf-8"))["state"]
    assert n == 2 and [c["id"] for c in R["conflicts"]] == ["k2", "k3"] == [c["id"] for c in R["report"]["conflicts"]]
    assert {c["id"] for c in R["bat_dong_bi_loai"]} == {"k1", "k4"}
    assert R["bat_dong_chay_bu"]["phien_ban"].endswith(":kpv-report")



# --- gộp theo chủ đề ---------------------------------------------------------

def _ev(i, vec, src="s1", q=None):
    return ExtractedEvidence(id=f"g{i}", claim_id=f"c{i}", source_id=src, quote=q or f"q{i}", embedding=vec)


def test_gop_chu_de_can_chung_trich_dan_va_giong():
    from vi_research_agent.evidence.conflict import gan_nhom_chu_de

    ev = [_ev(0, [1, 0, 0]), _ev(1, [0, 1, 0]), _ev(2, [0.05, 1, 0]),
          _ev(3, [0, 0, 1]), _ev(4, [0.99, 0.1, 0])]
    cf = [
        EvidenceConflict(id="x", evidence_id_a="g0", evidence_id_b="g1", loai="thoi_diem"),
        EvidenceConflict(id="y", evidence_id_a="g0", evidence_id_b="g2", loai="thoi_diem"),   # chung g0, g1≈g2 → cùng nhóm
        EvidenceConflict(id="z", evidence_id_a="g0", evidence_id_b="g3", loai="thoi_diem"),   # chung g0 nhưng g3 khác → riêng
        EvidenceConflict(id="w", evidence_id_a="g4", evidence_id_b="g2", loai="thoi_diem"),   # không chung, nhưng gần trùng → cùng nhóm
        EvidenceConflict(id="u", evidence_id_a="g0", evidence_id_b="g2", loai="cap_nhat"),    # cap_nhat không gộp với mâu thuẫn
    ]
    assert gan_nhom_chu_de(cf, ev) == 3
    assert cf[0].nhom == cf[1].nhom == cf[3].nhom == "x"
    assert cf[2].nhom == "z" and cf[4].nhom == "u"


def test_markdown_in_moi_nhom_mot_muc():
    from vi_research_agent.export.markdown import _khoi_bat_dong
    from vi_research_agent.models.schemas import BilingualReport

    r = BilingualReport(query="q", conflicts=[
        EvidenceConflict(id="x", evidence_id_a="e0", evidence_id_b="e1", source_url_a="u0", source_url_b="u1", loai="thoi_diem", mo_ta="Hiệu lực 1/1 hay 1/7", nhom="x"),
        EvidenceConflict(id="y", evidence_id_a="e0", evidence_id_b="e2", source_url_a="u0", source_url_b="u2", loai="thoi_diem", mo_ta="trùng ý", nhom="x"),
        EvidenceConflict(id="z", evidence_id_a="e3", evidence_id_b="e4", source_url_a="u3", source_url_b="u4", loai="so_lieu", mo_ta="Khác chủ đề"),
    ])
    md = "\n".join(_khoi_bat_dong(r, {"e0": "A0", "e1": "B1", "e2": "B2", "e3": "A3", "e4": "B4"}, {}))
    assert md.count("Hiệu lực 1/1 hay 1/7") == 1 and "trùng ý" not in md and "(2 cặp nguồn)" in md
    assert md.count(": A0") == 1 and ": B1" in md and ": B2" in md and "Khác chủ đề" in md


def test_khoi_bat_dong_prompt_moi_nhom_mot_dong():
    from vi_research_agent.report.sections import _khoi_bat_dong as kb

    cf = [EvidenceConflict(id="x", evidence_id_a="e0", evidence_id_b="e1", loai="thoi_diem", mo_ta="M1", nhom="x"),
          EvidenceConflict(id="y", evidence_id_a="e0", evidence_id_b="e2", loai="thoi_diem", mo_ta="M2", nhom="x")]
    s = kb(cf, {"e0"})
    assert "M1" in s and "M2" not in s


def test_ap_dung_lai_giu_bat_dong_bi_loai(tmp_path):
    import importlib.util
    from pathlib import Path

    from vi_research_agent.config import load_config
    from vi_research_agent.models.schemas import BilingualReport, Claim, PipelineState, ResearchPlan

    spec = importlib.util.spec_from_file_location("adl2", Path(__file__).resolve().parents[1] / "scripts" / "ap_dung_lai.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    st = PipelineState(plan=ResearchPlan(original_query="q", sub_queries=[]),
                       sources=[Source(id="s1", url="https://a.vn", raw_text="x")],
                       claims=[Claim(id="c", text="t", evidence_ids=["e0"])],
                       evidence=[ExtractedEvidence(id="e0", claim_id="c", source_id="s1", quote="q")],
                       report=BilingualReport(query="q"))
    p = tmp_path / "r.json"
    p.write_text(json.dumps({"state": st.model_dump(mode="json")}, ensure_ascii=False), encoding="utf-8")
    m.xu_ly_mot_run("r", None, tmp_path, load_config(), viet_lai=False)       # tạo bản gốc
    R = json.loads(p.read_text(encoding="utf-8"))
    R["state"]["bat_dong_bi_loai"] = [EvidenceConflict(id="b", evidence_id_a="e0", evidence_id_b="e0").model_dump(mode="json")]
    p.write_text(json.dumps(R, ensure_ascii=False), encoding="utf-8")       # như sau khi kiểm phạm vi
    m.xu_ly_mot_run("r", None, tmp_path, load_config(), viet_lai=False)
    assert [c["id"] for c in json.loads(p.read_text(encoding="utf-8"))["state"]["bat_dong_bi_loai"]] == ["b"]
