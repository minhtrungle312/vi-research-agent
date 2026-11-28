"""So sánh tương đồng giữa hai bằng chứng, với hai ngưỡng riêng biệt.

Bảng 1 (proposal, trục 'Gộp bằng chứng'): "Phân biệt hai ngưỡng: so sánh
trong cùng ngôn ngữ và so sánh xuyên ngôn ngữ", vì "khác biệt ngôn ngữ có thể
ảnh hưởng đến độ tương đồng của vector. Một ngưỡng cố định dễ gộp nhầm các
tài liệu cùng chủ đề nhưng không cùng nguồn gốc."

Các hàm ở đây nhận embedding đã tính sẵn (không tự gọi model nhúng) để dễ
unit test và tách rời khỏi chi phí tải BGE-M3.
"""
from __future__ import annotations

import numpy as np

from ..models.schemas import SourceLanguage
from ..preprocessing.embeddings import cosine_similarity


def same_language_similarity(embedding_a: list[float], embedding_b: list[float]) -> float:
    return cosine_similarity(np.asarray(embedding_a), np.asarray(embedding_b))


def cross_lingual_similarity(embedding_a: list[float], embedding_b: list[float]) -> float:
    """Về mặt toán học giống ``same_language_similarity`` (cùng không gian
    nhúng đa ngôn ngữ BGE-M3) — tách hàm riêng để nơi gọi luôn tường minh
    đang áp dụng ngưỡng nào, và để dễ thay đổi cách đo sau này (vd: thêm
    bước dịch máy trước khi so sánh) mà không ảnh hưởng nhánh cùng ngôn ngữ.
    """
    return cosine_similarity(np.asarray(embedding_a), np.asarray(embedding_b))


def is_near_duplicate(
    embedding_a: list[float],
    embedding_b: list[float],
    language_a: SourceLanguage,
    language_b: SourceLanguage,
    *,
    same_language_threshold: float,
    cross_lingual_threshold: float,
) -> tuple[bool, float]:
    """Trả về (có phải gần trùng lặp hay không, điểm tương đồng đã dùng).

    Chọn ngưỡng theo việc hai nguồn có cùng ngôn ngữ hay không, đúng theo
    trục thiết kế 'Gộp bằng chứng' ở Bảng 1.
    """
    same_language = (
        language_a == language_b and language_a != SourceLanguage.OTHER
    )
    if same_language:
        score = same_language_similarity(embedding_a, embedding_b)
        return score >= same_language_threshold, score
    score = cross_lingual_similarity(embedding_a, embedding_b)
    return score >= cross_lingual_threshold, score
