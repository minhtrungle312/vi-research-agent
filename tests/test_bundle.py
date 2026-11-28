"""Bundle là hợp đồng giữa hai lớp — các test ở đây pin đúng phần hợp đồng
đó: không chứa báo cáo, đọc lại được, và chịu được log cũ."""
import json

from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import (
    BilingualReport,
    Claim,
    EvidenceMetrics,
    ExtractedEvidence,
    PipelineState,
    ResearchPlan,
    Source,
    SubQuery,
    ThongKeBocTach,
    TruyVanDaPhat,
)
from vi_research_agent.report import bundle as bd


def _state() -> PipelineState:
    st = PipelineState()
    st.plan = ResearchPlan(
        original_query="học phí đại học công lập 2025",
        sub_queries=[SubQuery(id="sq1", text="mức trần học phí")],
    )
    st.sources = [Source(id="s1", url="https://vnexpress.net/a", title="A")]
    st.claims = [Claim(id="c1", text="Trần học phí tăng 10%")]
    st.evidence = [
        ExtractedEvidence(id="e1", claim_id="c1", source_id="s1", quote="tăng 10%")
    ]
    st.metrics = [
        EvidenceMetrics(
            claim_id="c1",
            raw_source_count=2,
            effective_evidence_count=1.0,
            independence_ratio=0.5,
        )
    ]
    st.query_log = [TruyVanDaPhat(loai="tim_kiem", noi_dung="học phí", so_nguon_moi=1)]
    st.extraction_stats = ThongKeBocTach(so_nguon_dua_vao=1, so_muc_giu_lai=1)
    st.queries_issued = 3
    st.steps_taken = 6
    st.report = BilingualReport(query="q", summary_vi="đã soạn", summary_en="drafted")
    return st


def test_bundle_khong_mang_theo_bao_cao():
    """Nếu bundle chứa báo cáo thì lớp soạn thảo có thể đọc ngược bản trước —
    ranh giới hai lớp mất tác dụng."""
    b = bd.tu_state(_state(), load_config())
    assert not hasattr(b, "report")
    assert "report" not in b.model_dump()


def test_bundle_giu_du_du_lieu_cho_muc_phuong_phap():
    b = bd.tu_state(_state(), load_config())
    assert b.ngan_sach.so_truy_van == 3
    assert b.ngan_sach.so_buoc == 6
    assert [e.noi_dung for e in b.query_log] == ["học phí"]
    assert b.extraction_stats is not None
    assert b.nguong["eec_canh_bao"] == load_config().report.eec_warning_threshold
    assert b.model_versions["embedding_model"]


def test_bundle_ghi_roi_doc_lai_khong_mat_gi(tmp_path):
    b = bd.tu_state(_state(), load_config(), run_id="r1")
    p = bd.ghi(b, tmp_path / "sub" / "b.json")
    lai = bd.doc(p)
    assert lai.model_dump() == b.model_dump()
    assert lai.run_id == "r1"


def test_doc_tu_choi_bundle_phien_ban_moi_hon(tmp_path):
    p = tmp_path / "b.json"
    p.write_text(json.dumps({"phien_ban": bd.PHIEN_BAN_BUNDLE + 1}), encoding="utf-8")
    try:
        bd.doc(p)
    except ValueError as e:
        assert "phiên bản" in str(e)
    else:
        raise AssertionError("phải raise thay vì đọc nhầm lược đồ cũ")


def test_dung_lai_bundle_tu_log_chay_cu():
    """Log chạy trước khi có nhật ký truy vấn vẫn phải soạn lại báo cáo được."""
    st = _state()
    du_lieu = st.model_dump(mode="json")
    for khoa in ("query_log", "extraction_stats", "seen_urls"):
        du_lieu.pop(khoa, None)
    b = bd.tu_run_log(
        {
            "run_id": "cu-01",
            "saved_at": "2026-01-01T00:00:00Z",
            "model_versions": {"report_llm": "x:y"},
            "config_snapshot": {"report": {"eec_warning_threshold": 3.0}},
            "state": du_lieu,
        }
    )
    assert b.run_id == "cu-01"
    assert b.query_log == []
    assert b.extraction_stats is None
    assert b.claims and b.metrics
    assert b.nguong["eec_canh_bao"] == 3.0


def test_tra_cuu_theo_id():
    b = bd.tu_state(_state(), load_config())
    assert b.nguon_theo_id()["s1"].title == "A"
    assert [e.id for e in b.bang_chung_theo_nhan_dinh()["c1"]] == ["e1"]
    assert b.chi_so_theo_nhan_dinh()["c1"].independence_ratio == 0.5
