"""Wrapper cho mô hình nhúng đa ngôn ngữ BGE-M3.

Dùng để so sánh tương đồng ngữ nghĩa giữa các tài liệu, kể cả khác ngôn ngữ
(mục 4.3 proposal: "các mô hình nhúng đa ngôn ngữ như BGE-M3 hỗ trợ so sánh
tương đồng ngữ nghĩa giữa các tài liệu khác ngôn ngữ"). Dùng ở bước 4 'Gộp
bằng chứng' để tính độ tương đồng cùng ngôn ngữ và xuyên ngôn ngữ với hai
ngưỡng riêng (Bảng 1).
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np

from .vietnamese_text import normalize_diacritics


class EmbeddingModel:
    def __init__(self, model_name: str = "BAAI/bge-m3", device: str = "cpu") -> None:
        self.model_name = model_name
        self.device = device
        self._model = None  # nạp lười (lazy) — tránh tải model nặng khi import

    def _ensure_loaded(self):
        if self._model is None:
            try:
                from sentence_transformers import SentenceTransformer
            except ImportError as exc:  # pragma: no cover
                raise ImportError(
                    "Cần cài `sentence-transformers`: pip install sentence-transformers"
                ) from exc
            self._model = SentenceTransformer(self.model_name, device=self.device)
        return self._model

    def encode(self, texts: list[str]) -> np.ndarray:
        """Trả về ma trận (n, d) đã chuẩn hoá L2 — để cosine similarity == dot product."""
        model = self._ensure_loaded()
        normalized_texts = [normalize_diacritics(t) for t in texts]
        embeddings = model.encode(
            normalized_texts, normalize_embeddings=True, convert_to_numpy=True
        )
        return embeddings


def cosine_similarity(vec_a: np.ndarray, vec_b: np.ndarray) -> float:
    """Cosine similarity — giả định vector đã chuẩn hoá L2 (xem ``EmbeddingModel.encode``).

    Kẹp về ``[-1, 1]``: hai văn bản trùng nhau cho dot product
    ``1.0000000000000002`` do sai số dấu phẩy động, và giá trị này được dùng
    trực tiếp làm ``DependencyEdge.weight`` (ràng buộc ``le=1.0``) nên vượt
    ngưỡng một phần tỉ tỉ cũng làm sập cả pipeline ở bước 4. Ca hai bài đăng
    lại y nguyên là ca thường gặp nhất của đồ thị phụ thuộc, không phải ca biên.
    """
    return float(np.clip(np.dot(vec_a, vec_b), -1.0, 1.0))


@lru_cache(maxsize=1)
def get_default_embedding_model() -> EmbeddingModel:
    from ..config import load_config

    cfg = load_config().embedding
    return EmbeddingModel(model_name=cfg.model, device=cfg.device)
