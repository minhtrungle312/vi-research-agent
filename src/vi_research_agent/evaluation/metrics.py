"""Các chỉ số đánh giá không cần LLM — tính trực tiếp từ dữ liệu pipeline.

Bốn trục đánh giá theo mục 3.2/5.5 proposal: độ bao phủ thông tin, độ độc
lập của bằng chứng, độ chính xác của trích dẫn, chất lượng báo cáo. Ba trục
đầu tính được thuần thuật toán (module này); trục "chất lượng báo cáo" cần
LLM chấm điểm theo rubric, xem ``evaluation/harness.py``.
"""
from __future__ import annotations

from ..models.schemas import (
    BilingualReport,
    Claim,
    EvidenceMetrics,
    ExtractedEvidence,
    ResearchPlan,
    Source,
)
from ..preprocessing.vietnamese_text import normalize_diacritics


def coverage_score(plan: ResearchPlan, claims: list[Claim]) -> float:
    """Tỉ lệ truy vấn con (bước 1) thực sự có ít nhất một Claim trả lời.

    Chỉ là proxy đơn giản cho "độ bao phủ thông tin" — không thay thế đánh
    giá con người/LLM về việc câu trả lời có *đầy đủ* hay không, chỉ đo việc
    tác tử có *chạm tới* từng nhánh kế hoạch đã đề ra hay không.
    """
    if not plan.sub_queries:
        return 0.0
    addressed = {c.sub_query_id for c in claims if c.sub_query_id}
    covered = sum(1 for sq in plan.sub_queries if sq.id in addressed)
    return covered / len(plan.sub_queries)


def mean_independence_ratio(metrics: list[EvidenceMetrics], *, weighted: bool = True) -> float:
    """IR trung bình trên toàn bộ Claim của một báo cáo.

    ``weighted=True`` (mặc định): trọng số theo ``raw_source_count`` — một
    Claim có nhiều nguồn đóng góp nhiều hơn vào đánh giá tổng thể, tương tự
    cách IR được định nghĩa ở cấp Claim.
    """
    if not metrics:
        return 0.0
    if not weighted:
        return sum(m.independence_ratio for m in metrics) / len(metrics)
    total_weight = sum(m.raw_source_count for m in metrics)
    if total_weight == 0:
        return 0.0
    return sum(m.independence_ratio * m.raw_source_count for m in metrics) / total_weight


def citation_accuracy(
    report: BilingualReport,
    evidence_by_id: dict[str, ExtractedEvidence],
    source_by_id: dict[str, Source],
) -> float:
    """Tỉ lệ câu trong báo cáo có trích dẫn thực sự truy ngược được về nguồn.

    Đối phó trực tiếp với rủi ro nêu ở mục 2 proposal (Walters & Wilder, 2023:
    tỉ lệ trích dẫn bịa đặt cao ở GPT-3.5/GPT-4): với mỗi câu, kiểm tra đoạn
    trích (``ExtractedEvidence.quote``) của MỌI evidence được dẫn có thực sự
    xuất hiện (sau chuẩn hoá) trong nội dung thô của Source tương ứng hay
    không. Đây là kiểm tra "grounding" ở mức chuỗi con — không thay thế việc
    LLM chấm điểm mức độ diễn giải có trung thực với nguồn hay không.
    """
    if not report.statements:
        return 0.0

    def _statement_is_grounded(evidence_ids: list[str]) -> bool:
        if not evidence_ids:
            return False
        for eid in evidence_ids:
            evidence = evidence_by_id.get(eid)
            if evidence is None:
                return False
            source = source_by_id.get(evidence.source_id)
            if source is None:
                return False
            quote = normalize_diacritics(evidence.quote).strip().lower()
            raw_text = normalize_diacritics(source.raw_text).lower()
            if not quote or quote not in raw_text:
                return False
        return True

    grounded = sum(
        1 for s in report.statements if _statement_is_grounded(s.evidence_ids)
    )
    return grounded / len(report.statements)
