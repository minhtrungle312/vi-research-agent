"""Cài đặt LLMClient dùng Anthropic Claude API.

Yêu cầu biến môi trường ``ANTHROPIC_API_KEY`` (xem .env.example).

Ba điều rút ra từ lần chạy thật 17/10/2026, cài đặt dưới đây xử lý cả ba:

* SDK 1.x bỏ ``temperature``/``top_p`` khỏi ``messages.create()`` — không truyền.
* Mô hình đời mới mặc định "suy nghĩ thích ứng": phần suy nghĩ và phần chữ
  cùng trừ vào ``max_tokens``. Lượt viết báo cáo đã tiêu hết 8192/8192 token
  cho suy nghĩ và trả về 0 ký tự — nơi gọi chỉ thấy ``JSONDecodeError`` ở ký
  tự 0. Nay ``thinking``/``effort`` cấu hình được, ``stop_reason`` được ghi
  vào nhật ký, và phản hồi rỗng vì hết trần được thử lại MỘT lần với trần gấp
  đôi trước khi báo lỗi rõ nghĩa.
* SDK từ chối gọi không-streaming khi ``max_tokens`` lớn (ước tính > 10 phút,
  khoảng > 21k token). Client luôn dùng streaming nên trần cao không vỡ.
"""
from __future__ import annotations

import logging
from typing import Any, Optional

from .base import LLMClient, LLMMessage, PhanHoiBiCat, PhanHoiRong  # noqa: F401 — xuất lại
from .retry import with_retry

logger = logging.getLogger(__name__)

# Trần mặc định khi cả config lẫn nơi gọi đều không chỉ định. Chỉ phần token
# thực sinh ra mới bị tính tiền, nên trần cao không làm lượt bình thường đắt hơn.
MAX_TOKENS_MAC_DINH = 16_000
# Trần tuyệt đối cho lượt thử lại.
MAX_TOKENS_TRAN = 64_000


class AnthropicLLMClient(LLMClient):
    def __init__(
        self,
        model: str,
        temperature: float = 0.2,
        *,
        max_tokens: Optional[int] = None,
        thinking: Optional[str] = None,
        effort: Optional[str] = None,
    ) -> None:
        super().__init__(model=model, temperature=temperature)
        try:
            import anthropic
        except ImportError as exc:  # pragma: no cover - hướng dẫn cài đặt
            raise ImportError(
                "Cần cài `anthropic`: pip install anthropic"
            ) from exc
        self._client = anthropic.Anthropic()
        self.max_tokens_mac_dinh = max_tokens or MAX_TOKENS_MAC_DINH
        self.thinking = thinking
        self.effort = effort
        # Chỉ thử lại lỗi tạm thời (mạng/rate-limit/lỗi phía server) — lỗi do
        # tham số sai (vd BadRequestError) không nên thử lại vô ích.
        self._retryable_exceptions = (
            anthropic.APIConnectionError,
            anthropic.APITimeoutError,
            anthropic.RateLimitError,
            anthropic.InternalServerError,
        )

    def _tham_so(
        self, messages: list[LLMMessage], system: Optional[str], max_tokens: int
    ) -> dict[str, Any]:
        tham_so: dict[str, Any] = {
            "model": self.model,
            "system": system or "",
            "max_tokens": max_tokens,
            # KHÔNG truyền temperature: SDK anthropic 1.x bỏ hẳn tham số này
            # (và top_p) — truyền vào là TypeError ngay lượt gọi đầu tiên.
            "messages": [{"role": m.role, "content": m.content} for m in messages],
        }
        if self.thinking:
            tham_so["thinking"] = {"type": self.thinking}
        if self.effort:
            tham_so["output_config"] = {"effort": self.effort}
        return tham_so

    def _mot_luot(
        self, messages: list[LLMMessage], system: Optional[str], max_tokens: int
    ) -> tuple[str, Optional[str]]:
        tham_so = self._tham_so(messages, system, max_tokens)

        def goi() -> tuple[str, dict[str, Any]]:
            def _stream():
                # Streaming luôn: SDK từ chối gọi thường khi max_tokens lớn.
                with self._client.messages.stream(**tham_so) as s:
                    return s.get_final_message()

            response = with_retry(_stream, retry_on=self._retryable_exceptions)
            text = "".join(
                block.text for block in response.content if block.type == "text"
            )
            usage = getattr(response, "usage", None)
            return text, {
                "token_in": getattr(usage, "input_tokens", None),
                "token_out": getattr(usage, "output_tokens", None),
                "stop_reason": getattr(response, "stop_reason", None),
            # 13/11/2026: tên mô hình API trả về (định danh có ngày) — §6.7.1.
            "model_tra_ve": getattr(response, "model", None),
            }

        ket_qua: dict[str, Optional[str]] = {}

        def goi_va_nho() -> tuple[str, dict[str, Any]]:
            text, usage = goi()
            ket_qua["stop_reason"] = usage.get("stop_reason")
            return text, usage

        text = self._ghi_luot_goi(
            goi_va_nho, messages=messages, system=system, max_tokens=max_tokens
        )
        return text, ket_qua.get("stop_reason")

    def complete(
        self,
        messages: list[LLMMessage],
        *,
        system: Optional[str] = None,
        max_tokens: Optional[int] = None,
    ) -> str:
        tran = max_tokens or self.max_tokens_mac_dinh
        text, ly_do = self._mot_luot(messages, system, tran)
        if text.strip():
            if ly_do == "max_tokens":
                raise PhanHoiBiCat(
                    f"Phản hồi của {self.model} bị cắt ở trần max_tokens={tran} "
                    f"(đã viết {len(text)} ký tự). Lượt gọi này cần sinh quá "
                    "nhiều — ở bước báo cáo, dùng report.synthesis_mode: "
                    "per_section hoặc tăng llm.report.max_tokens."
                )
            return text
        if ly_do == "max_tokens" and tran < MAX_TOKENS_TRAN:
            tran_moi = min(tran * 2, MAX_TOKENS_TRAN)
            logger.warning(
                "Mô hình dùng hết %d token mà không trả chữ (có thể do suy nghĩ "
                "dài) — thử lại một lần với max_tokens=%d.",
                tran,
                tran_moi,
            )
            text, ly_do = self._mot_luot(messages, system, tran_moi)
            tran = tran_moi
            if text.strip():
                if ly_do == "max_tokens":
                    raise PhanHoiBiCat(
                        f"Phản hồi của {self.model} bị cắt ở trần max_tokens={tran} "
                        f"(đã viết {len(text)} ký tự) sau khi thử lại."
                    )
                return text
        raise PhanHoiRong(
            f"Mô hình {self.model} trả về 0 ký tự chữ (stop_reason={ly_do}, "
            f"max_tokens={tran}). Nếu stop_reason=max_tokens: phần suy nghĩ đã "
            "dùng hết trần — đặt llm.report.thinking: disabled hoặc tăng "
            "llm.report.max_tokens trong config/default.yaml."
        )
