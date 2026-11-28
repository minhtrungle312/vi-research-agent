"""Bộ đánh giá tác tử nghiên cứu sâu tiếng Việt (mục 3.2/5.5 proposal).

Kết hợp:
  - Ba chỉ số tính thẳng từ dữ liệu (``evaluation/metrics.py``): độ bao phủ,
    IR trung bình, độ chính xác trích dẫn.
  - Chấm điểm chất lượng báo cáo bằng LLM theo rubric, dùng model **chấm
    điểm** (``llm.factory.get_scoring_llm``) — cố ý tách khỏi model **tạo
    báo cáo** để hạn chế thiên vị tự chấm điểm bài của chính mình (mục 5.5).
"""
from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field

from ..llm.base import LLMClient, LLMMessage
from ..models.schemas import PipelineState
from .metrics import citation_accuracy, coverage_score, mean_independence_ratio

_REPORT_QUALITY_RUBRIC = """\
Bạn là người chấm điểm độc lập cho một báo cáo nghiên cứu song ngữ Việt-Anh
do một tác tử AI tạo ra. Chấm theo đúng các tiêu chí sau, mỗi tiêu chí điểm
từ 1 (rất kém) đến 5 (rất tốt):

- accuracy: độ chính xác của nội dung so với bằng chứng được trích dẫn
- evidence_completeness: độ đầy đủ của bằng chứng cho các nhận định chính
- citation_precision: độ chính xác của trích dẫn (có đúng nguồn không)
- terminology_consistency: tính nhất quán thuật ngữ giữa bản Việt và bản Anh
- english_fluency: (chỉ áp dụng cho phần tiếng Anh) đúng nghĩa, tự nhiên, dễ hiểu
- vietnamese_academic_style: (chỉ áp dụng cho phần tiếng Việt) phù hợp văn phong học thuật

Trả lời bằng JSON với đúng các khoá trên (giá trị số nguyên 1-5) và thêm khoá
"comments" (chuỗi, giải thích ngắn gọn bằng tiếng Việt).
"""


class ReportQualityScores(BaseModel):
    accuracy: int = Field(ge=1, le=5)
    evidence_completeness: int = Field(ge=1, le=5)
    citation_precision: int = Field(ge=1, le=5)
    terminology_consistency: int = Field(ge=1, le=5)
    english_fluency: int = Field(ge=1, le=5)
    vietnamese_academic_style: int = Field(ge=1, le=5)
    comments: str = ""


class EvaluationResult(BaseModel):
    coverage: float
    mean_independence_ratio: float
    citation_accuracy: float
    report_quality: Optional[ReportQualityScores] = None


class EvaluationHarness:
    def __init__(self, scoring_llm: Optional[LLMClient] = None) -> None:
        self.scoring_llm = scoring_llm

    def evaluate(self, state: PipelineState) -> EvaluationResult:
        assert state.plan is not None, "PipelineState.plan phải được điền trước khi đánh giá"
        assert state.report is not None, "PipelineState.report phải được điền trước khi đánh giá"

        evidence_by_id = {e.id: e for e in state.evidence}
        source_by_id = {s.id: s for s in state.sources}

        result = EvaluationResult(
            coverage=coverage_score(state.plan, state.claims),
            mean_independence_ratio=mean_independence_ratio(state.metrics),
            citation_accuracy=citation_accuracy(state.report, evidence_by_id, source_by_id),
        )

        if self.scoring_llm is not None:
            result.report_quality = self._grade_report_quality(state)
        return result

    def _grade_report_quality(self, state: PipelineState) -> ReportQualityScores:
        report = state.report
        assert report is not None
        user_content = (
            f"Câu hỏi nghiên cứu: {report.query}\n\n"
            f"--- Tóm tắt tiếng Việt ---\n{report.summary_vi}\n\n"
            f"--- Tóm tắt tiếng Anh ---\n{report.summary_en}\n\n"
            f"Số câu có trích dẫn: {len(report.statements)}"
        )
        raw = self.scoring_llm.complete_json(  # type: ignore[union-attr]
            [LLMMessage(role="user", content=user_content)],
            system=_REPORT_QUALITY_RUBRIC,
        )
        return ReportQualityScores.model_validate(raw)
