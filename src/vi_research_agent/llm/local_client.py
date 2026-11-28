"""Cài đặt LLMClient cho mô hình nhỏ chạy cục bộ.

Theo mục 5.5 proposal: "các tác vụ đơn giản như đọc và tóm tắt tài liệu có
thể sử dụng mô hình nhỏ chạy cục bộ để giảm chi phí". Cài đặt này gọi một
endpoint tương thích OpenAI (vd: vLLM, Ollama, LM Studio) chạy tại địa chỉ
cấu hình trong ``config/default.yaml -> llm.local_reader.endpoint`` — không
gắn cứng vào một runtime cụ thể.
"""
from __future__ import annotations

from typing import Any, Optional

from .base import LLMClient, LLMMessage
from .retry import with_retry


class LocalLLMClient(LLMClient):
    _CHI_DAN_JSON = "\n\nTrả lời DUY NHẤT bằng JSON hợp lệ."

    def __init__(self, model: str, endpoint: str, temperature: float = 0.2) -> None:
        super().__init__(model=model, temperature=temperature)
        self.endpoint = endpoint
        try:
            import openai
        except ImportError as exc:  # pragma: no cover
            raise ImportError(
                "Cần cài `openai` (dùng làm client cho endpoint tương thích "
                "OpenAI của server cục bộ): pip install openai"
            ) from exc
        # Server cục bộ (vLLM/Ollama/LM Studio) thường không cần API key thật.
        self._client = openai.OpenAI(base_url=endpoint, api_key="local-not-required")
        # Server cục bộ có thể đang khởi động/quá tải — retry đáng giá hơn
        # cả với client từ xa vì đây thường là lỗi tạm thời trên máy người
        # dùng, không phải lỗi hạn mức API.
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
        max_tokens: int = 2048,
    ) -> str:
        payload = []
        if system:
            payload.append({"role": "system", "content": system})
        payload.extend({"role": m.role, "content": m.content} for m in messages)
        def goi() -> tuple[str, dict[str, Any]]:
            response = with_retry(
                lambda: self._client.chat.completions.create(
                    model=self.model,
                    temperature=self.temperature,
                    max_tokens=max_tokens,
                    messages=payload,
                ),
                retry_on=self._retryable_exceptions,
            )
            usage = getattr(response, "usage", None)
            return response.choices[0].message.content or "", {
                "token_in": getattr(usage, "prompt_tokens", None),
                "token_out": getattr(usage, "completion_tokens", None),
            }

        return self._ghi_luot_goi(
            goi, messages=messages, system=system, max_tokens=max_tokens
        )
