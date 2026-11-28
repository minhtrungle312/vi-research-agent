"""Hiệu chỉnh ngưỡng tương đồng xuyên ngôn ngữ bằng dữ liệu thật.

Bảng 1 (proposal, trục 'Gộp bằng chứng') chọn ngưỡng ``0.85`` cho so sánh
xuyên ngôn ngữ như một giả thuyết ban đầu hợp lý; mục 4.3 nêu rõ PhoMT/MTet
"là cơ sở để kiểm chứng khả năng nhận diện tương đương ngữ nghĩa Việt và
Anh" — module này hiện thực hoá đúng việc kiểm chứng đó.
"""
from __future__ import annotations

from typing import Optional

import numpy as np
from pydantic import BaseModel

from ..preprocessing.embeddings import EmbeddingModel, cosine_similarity
from .datasets import CrossLingualPair

_DEFAULT_FALLBACK_THRESHOLD = 0.85  # khớp evidence_merging.cross_lingual_similarity_threshold


class CalibrationReport(BaseModel):
    num_pairs: int
    positive_similarities: list[float]
    """Độ tương đồng của các cặp (en, vi) THỰC SỰ là bản dịch của nhau."""
    negative_similarities: list[float]
    """Độ tương đồng của các cặp câu ghép ngẫu nhiên (không liên quan)."""
    positive_mean: float
    negative_mean: float
    suggested_threshold: float
    """Ngưỡng tối đa hoá chỉ số Youden's J (TPR - FPR) trên dữ liệu này."""


def _sweep_youden_j(
    positive: list[float], negative: list[float], num_steps: int = 50
) -> float:
    """Quét ngưỡng trong [0.50, 0.99], chọn ngưỡng tối đa hoá TPR - FPR
    (Youden's J) — cách làm chuẩn để chọn điểm cắt nhị phân khi có cả ví dụ
    dương và âm, không cần giả định phân phối cụ thể."""
    if not positive or not negative:
        return _DEFAULT_FALLBACK_THRESHOLD
    best_threshold = _DEFAULT_FALLBACK_THRESHOLD
    best_j = -1.0
    for step in range(num_steps + 1):
        threshold = 0.50 + (0.49 * step / num_steps)
        tpr = sum(1 for s in positive if s >= threshold) / len(positive)
        fpr = sum(1 for s in negative if s >= threshold) / len(negative)
        j = tpr - fpr
        if j > best_j:
            best_j = j
            best_threshold = threshold
    return best_threshold


def calibrate_cross_lingual_threshold(
    pairs: list[CrossLingualPair],
    embedding_model: EmbeddingModel,
    *,
    num_negative_samples: Optional[int] = None,
) -> CalibrationReport:
    """Ước lượng ngưỡng tương đồng xuyên ngôn ngữ bằng dữ liệu PhoMT/MTet.

    Ví dụ DƯƠNG TÍNH: mỗi cặp (en, vi) trong ``pairs`` — đúng là hai bản
    dịch của nhau, kỳ vọng độ tương đồng CAO.
    Ví dụ ÂM TÍNH: ghép câu en của cặp thứ i với câu vi của cặp thứ (i+1) —
    hai câu không liên quan (dịch chỉ số 1 vị trí, xác định/tái lập được,
    không cần random seed), kỳ vọng độ tương đồng THẤP.
    """
    if not pairs:
        raise ValueError("Cần ít nhất 1 cặp câu để hiệu chỉnh ngưỡng")

    n = len(pairs)
    en_vectors = embedding_model.encode([p.en for p in pairs])
    vi_vectors = embedding_model.encode([p.vi for p in pairs])

    positive_similarities = [
        cosine_similarity(en_vectors[i], vi_vectors[i]) for i in range(n)
    ]

    negative_similarities: list[float] = []
    if n > 1:
        num_negative = num_negative_samples or n
        for i in range(min(num_negative, n)):
            j = (i + 1) % n  # dịch chỉ số 1 vị trí -> ghép cặp không liên quan
            negative_similarities.append(cosine_similarity(en_vectors[i], vi_vectors[j]))

    return CalibrationReport(
        num_pairs=n,
        positive_similarities=positive_similarities,
        negative_similarities=negative_similarities,
        positive_mean=float(np.mean(positive_similarities)),
        negative_mean=float(np.mean(negative_similarities)) if negative_similarities else 0.0,
        suggested_threshold=_sweep_youden_j(positive_similarities, negative_similarities),
    )
