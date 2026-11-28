"""Cài đặt LLMClient dùng OpenAI API.

Yêu cầu biến môi trường ``OPENAI_API_KEY`` (xem .env.example).
"""
from __future__ import annotations

from typing import Any, Optional

from .base import LLMClient, LLMMessage
from .retry import with_retry


class OpenAILLMClient(LLMClient):
    def __init__(self, model: str, temperature: float = 0.2) -> None:
        super().__init__(model=model, temperature=temperature)
        try:
            import openai
        except ImportError as exc:  # pragma: no cover - hướng dẫn cài đặt
            raise ImportError("Cần cài `openai`: pip install openai") from exc
        self._client = openai.OpenAI()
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
        max_tokens: int = 4096,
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
