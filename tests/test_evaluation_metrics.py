from vi_research_agent.evaluation.metrics import (
    citation_accuracy,
    coverage_score,
    mean_independence_ratio,
)
from vi_research_agent.models.schemas import (
    BilingualReport,
    Claim,
    CitedStatement,
    EvidenceMetrics,
    ExtractedEvidence,
    ResearchPlan,
    Source,
    SubQuery,
)


def test_coverage_score_counts_addressed_sub_queries():
    sq1, sq2 = SubQuery(text="a"), SubQuery(text="b")
    plan = ResearchPlan(original_query="q", sub_queries=[sq1, sq2])
    claims = [Claim(text="c1", sub_query_id=sq1.id)]
    assert coverage_score(plan, claims) == 0.5


def test_coverage_score_empty_plan_is_zero():
    plan = ResearchPlan(original_query="q", sub_queries=[])
    assert coverage_score(plan, []) == 0.0


def test_mean_independence_ratio_weighted_by_source_count():
    metrics = [
        EvidenceMetrics(
            claim_id="c1", raw_source_count=1, effective_evidence_count=1.0, independence_ratio=1.0
        ),
        EvidenceMetrics(
            claim_id="c2", raw_source_count=3, effective_evidence_count=1.5, independence_ratio=0.5
        ),
    ]
    # weighted mean = (1*1.0 + 3*0.5) / 4 = 0.625
    assert mean_independence_ratio(metrics) == 0.625
    assert mean_independence_ratio(metrics, weighted=False) == 0.75


def test_citation_accuracy_flags_ungrounded_quote():
    source = Source(url="https://a.vn", raw_text="Nội dung gốc có số liệu ABC.")
    grounded_evidence = ExtractedEvidence(
        source_id=source.id, claim_id="c1", quote="số liệu ABC"
    )
    fabricated_evidence = ExtractedEvidence(
        source_id=source.id, claim_id="c1", quote="số liệu XYZ không tồn tại"
    )
    report = BilingualReport(
        query="q",
        statements=[
            CitedStatement(text_vi="v1", text_en="e1", evidence_ids=[grounded_evidence.id]),
            CitedStatement(text_vi="v2", text_en="e2", evidence_ids=[fabricated_evidence.id]),
        ],
    )
    evidence_by_id = {
        grounded_evidence.id: grounded_evidence,
        fabricated_evidence.id: fabricated_evidence,
    }
    accuracy = citation_accuracy(report, evidence_by_id, {source.id: source})
    assert accuracy == 0.5
