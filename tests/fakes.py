"""Đối tượng giả lập dùng chung cho test — KHÔNG phải file test (không có
tiền tố ``test_``, pytest sẽ không tự thu thập).

Cho phép test pipeline/orchestrator mà không cần API key thật: ``FakeLLMClient``
trả JSON/text đã chuẩn bị sẵn theo thứ tự gọi, ``FakeSearchProvider`` trả
``Source`` theo query, ``FakeEmbeddingModel`` trả vector xác định trước (hoặc
sinh vector giả lập ổn định theo hash văn bản nếu không chỉ định).
"""
from __future__ import annotations

from typing import Any, Callable, Optional, Union

import hashlib

import numpy as np

from vi_research_agent.llm.base import LLMClient, LLMMessage
from vi_research_agent.models.schemas import Source
from vi_research_agent.search.base import SearchProvider

# Một phần tử trong hàng đợi phản hồi có thể là: dict cố định, Exception cần
# raise, hoặc callable(messages, system) -> dict — dùng callable khi phản
# hồi cần THAM CHIẾU ID THẬT xuất hiện trong prompt (vd: claim_id, sub_query_id
# do pipeline sinh ra lúc chạy, test không biết trước) thay vì đoán/hardcode.
_JsonResponse = Union[dict, BaseException, Callable[[list, Optional[str]], dict]]


class FakeLLMClient(LLMClient):
    """Trả lần lượt các phần tử trong ``json_responses``/``text_responses``
    theo đúng thứ tự được gọi — hết danh sách thì trả rỗng thay vì raise, để
    lỗi "gọi nhiều hơn dự kiến" hiện ra ở assertion của test thay vì traceback
    khó hiểu."""

    def __init__(
        self,
        json_responses: Optional[list[_JsonResponse]] = None,
        text_responses: Optional[list[str]] = None,
    ) -> None:
        super().__init__(model="fake-model")
        self._json_responses = list(json_responses or [])
        self._text_responses = list(text_responses or [])
        self.calls: list[dict] = []

    def complete(
        self,
        messages: list[LLMMessage],
        *,
        system: Optional[str] = None,
        max_tokens: int = 4096,
    ) -> str:
        self.calls.append({"kind": "complete", "messages": messages, "system": system})
        return self._text_responses.pop(0) if self._text_responses else ""

    def complete_json(
        self,
        messages: list[LLMMessage],
        *,
        system: Optional[str] = None,
        max_tokens: int = 4096,
    ) -> dict[str, Any]:
        self.calls.append(
            {"kind": "complete_json", "messages": messages, "system": system}
        )
        response = self._json_responses.pop(0) if self._json_responses else {}
        if isinstance(response, BaseException):
            # Cho phép test mô phỏng lỗi parse JSON (vd: ValueError) mà
            # pipeline cần bắt và bỏ qua thay vì crash — xem
            # step3_extraction.py::_collect_raw_items.
            raise response
        if callable(response):
            response = response(messages, system)
        return response


class FakeSearchProvider(SearchProvider):
    def __init__(
        self,
        responses_by_query: Optional[dict[str, list[Source]]] = None,
        default: Optional[list[Source]] = None,
    ) -> None:
        self.responses_by_query = responses_by_query or {}
        self.default = default if default is not None else []
        self.calls: list[dict] = []

    def search(
        self,
        query: str,
        max_results: int = 8,
        *,
        include_domains: Optional[list[str]] = None,
    ) -> list[Source]:
        self.calls.append(
            {"query": query, "max_results": max_results, "include_domains": include_domains}
        )
        return self.responses_by_query.get(query, self.default)


class FakeEmbeddingModel:
    """Duck-typed thay cho ``preprocessing.embeddings.EmbeddingModel`` — chỉ
    cần có ``.encode(texts) -> np.ndarray`` vì các hàm dùng đến nó không ràng
    buộc kiểu tại runtime.

    Vector cho văn bản không có trong ``vector_for_text`` được sinh xác định
    (deterministic) theo hash của chuỗi, để cùng một input luôn ra cùng
    vector trong một lần chạy test — nhưng KHÔNG mang ý nghĩa ngữ nghĩa thật,
    chỉ đủ để kiểm tra luồng dữ liệu (shape, kiểu) không vỡ.
    """

    def __init__(self, vector_for_text: Optional[dict[str, list[float]]] = None) -> None:
        self.vector_for_text = vector_for_text or {}
        self.calls: list[list[str]] = []

    def encode(self, texts: list[str]) -> np.ndarray:
        self.calls.append(list(texts))
        vectors = []
        for text in texts:
            if text in self.vector_for_text:
                vec = np.asarray(self.vector_for_text[text], dtype=float)
            else:
                # hashlib chứ không hash(): hash() của Python đổi theo từng tiến
                # trình (PYTHONHASHSEED), nên vector — và mọi test dựa vào nó —
                # đổi theo lần chạy. 64 chiều chứ không 2: với vector 2 chiều,
                # hai câu bất kỳ có ~14% cơ hội cosine ≥ 0,9, tức bị coi là
                # trùng lặp; với 64 chiều cosine ngẫu nhiên ~ N(0, 1/64).
                seed = int.from_bytes(hashlib.sha256(text.encode("utf-8")).digest()[:8], "little")
                vec = np.random.default_rng(seed).normal(size=64)
            norm = np.linalg.norm(vec)
            vectors.append(vec / norm if norm > 0 else vec)
        return np.array(vectors)
