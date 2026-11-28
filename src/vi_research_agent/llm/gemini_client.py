"""LLMClient cho Gemini API qua endpoint tương thích OpenAI của Google.

Dùng làm mô hình CHẤM ĐIỂM (mục 5.5 đề cương): khác hãng với mô hình viết báo
cáo (Anthropic), nên mô hình không tự chấm bài của chính nó. Gói miễn phí của
Gemini API đủ cho vai trò này vì bước chấm điểm chỉ gọi một lượt mỗi lần chạy.

Khoá đọc từ biến môi trường ``GEMINI_API_KEY`` (tạo ở Google AI Studio). Lưu ý
khi viết luận văn: ở gói miễn phí, Google dùng nội dung gửi lên để cải thiện
sản phẩm — ở đây nội dung là trích đoạn từ bài báo công khai.

Dùng SDK ``openai`` chứ không dùng SDK riêng của Google: repo đã phụ thuộc
``openai``, và Google công bố endpoint này cho đúng mục đích đó.
"""
from __future__ import annotations

import os
from typing import Any, Optional

from .base import LLMClient, LLMMessage
from .retry import with_retry

ENDPOINT_MAC_DINH = "https://generativelanguage.googleapis.com/v1beta/openai/"
BIEN_KHOA = "GEMINI_API_KEY"


class GeminiLLMClient(LLMClient):
    def __init__(
        self,
        model: str,
        temperature: float = 0.0,
        *,
        endpoint: Optional[str] = None,
        reasoning_effort: Optional[str] = "low",
    ) -> None:
        super().__init__(model=model, temperature=temperature)
        khoa = os.environ.get(BIEN_KHOA)
        if not khoa:
            raise ValueError(
                f"Chưa đặt {BIEN_KHOA} — tạo khoá ở Google AI Studio rồi thêm vào .env"
            )
        try:
            import openai
        except ImportError as exc:  # pragma: no cover
            raise ImportError("Cần cài `openai`: pip install openai") from exc
        self._client = openai.OpenAI(base_url=endpoint or ENDPOINT_MAC_DINH, api_key=khoa)
        # Gemini Flash đời 3.x là mô hình có bước suy nghĩ. Mức "low" giữ phần
        # suy nghĩ ngắn: việc ở đây là phân loại cặp nhận định, không cần suy
        # luận dài, và suy nghĩ dài làm chậm, tốn hạn mức, dễ cắt cụt JSON.
        self.reasoning_effort = reasoning_effort
        # Gói miễn phí giới hạn số request/phút, nên RateLimitError đáng thử lại.
        self._retryable_exceptions = (
            openai.APIConnectionError,
            openai.APITimeoutError,
            openai.RateLimitError,
            openai.InternalServerError,
        )

    def complete(
        self,
        messages: list[LLMMessage],
        *,
        system: Optional[str] = None,
        max_tokens: Optional[int] = None,
    ) -> str:
        payload: list[dict[str, str]] = []
        if system:
            payload.append({"role": "system", "content": system})
        payload.extend({"role": m.role, "content": m.content} for m in messages)
        tham_so: dict[str, Any] = {
            "model": self.model,
            "temperature": self.temperature,
            "messages": payload,
        }
        if max_tokens is not None:
            tham_so["max_tokens"] = max_tokens
        if self.reasoning_effort:
            tham_so["reasoning_effort"] = self.reasoning_effort

        def goi() -> tuple[str, dict[str, Any]]:
            response = with_retry(
                lambda: self._client.chat.completions.create(**tham_so),
                retry_on=self._retryable_exceptions,
            )
            usage = getattr(response, "usage", None)
            return response.choices[0].message.content or "", {
                "token_in": getattr(usage, "prompt_tokens", None),
                "token_out": getattr(usage, "completion_tokens", None),
            "model_tra_ve": getattr(response, "model", None),  # 13/11/2026, §6.7.1
            }

        return self._ghi_luot_goi(
            goi, messages=messages, system=system, max_tokens=max_tokens
        )
