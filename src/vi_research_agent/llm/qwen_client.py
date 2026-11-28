"""LLMClient cho Qwen qua endpoint tương thích OpenAI của Alibaba Cloud Model Studio.

Một lựa chọn THAY THẾ cho Claude ở vai trò ``report`` (lập kế hoạch, bóc tách,
viết báo cáo) để giảm chi phí thực nghiệm — client Anthropic vẫn giữ nguyên và
chọn lại được bằng ``llm.report_chon`` (xem config/default.yaml).

Khoá đọc từ ``DASHSCOPE_API_KEY``. Khoá gắn với VÙNG: khoá tạo ở vùng Singapore
chỉ dùng được với endpoint Singapore. Endpoint lấy theo thứ tự: ``endpoint``
trong config → biến ``DASHSCOPE_BASE_URL`` → endpoint Singapore mặc định.

Ba điều xử lý ở đây, rút từ các lần chạy thật với Claude ngày 17/10/2026:

* **Tắt suy nghĩ mặc định** (``enable_thinking: false`` gửi qua ``extra_body``
  vì không phải tham số chuẩn của OpenAI). Bật thì token suy nghĩ tính giá
  riêng và có thể ăn hết trần ``max_tokens`` — đúng lỗi lượt báo cáo trả 0 ký
  tự hôm 17/10.
* **Đọc ``finish_reason``**: ``length`` mà có chữ → ``PhanHoiBiCat``; không có
  chữ → ``PhanHoiRong``. Nơi gọi (report/sections.py) xử lý hai lỗi này theo
  từng mục, thay vì nhận một ``JSONDecodeError`` khó hiểu.
* **Ghi tên mô hình API trả về** (``model_tra_ve``) vào nhật ký: tên gọi chung
  như ``qwen3.7-plus`` có thể trỏ sang bản mới; luận văn cần biết chính xác bản
  nào đã chạy (đề cương §6.7.1). Nên dùng ID có ngày, vd
  ``qwen3.7-flash-2026-07-15``.
"""
from __future__ import annotations

import os
from typing import Any, Optional

from .base import LLMClient, LLMMessage, PhanHoiBiCat, PhanHoiRong
from .retry import with_retry

ENDPOINT_MAC_DINH = "https://dashscope-intl.aliyuncs.com/compatible-mode/v1"
BIEN_KHOA = "DASHSCOPE_API_KEY"
BIEN_ENDPOINT = "DASHSCOPE_BASE_URL"
# Trần mặc định khi cả config lẫn nơi gọi đều không đặt. 4096 (mặc định cũ của
# client OpenAI) đủ cho bóc tách nhưng dễ cắt một mục báo cáo song ngữ dài.
MAX_TOKENS_MAC_DINH = 8192


class QwenLLMClient(LLMClient):
    def __init__(
        self,
        model: str,
        temperature: float = 0.2,
        *,
        endpoint: Optional[str] = None,
        max_tokens: Optional[int] = None,
        thinking: Optional[str] = None,
    ) -> None:
        super().__init__(model=model, temperature=temperature)
        khoa = os.environ.get(BIEN_KHOA)
        if not khoa:
            raise ValueError(
                f"Chưa đặt {BIEN_KHOA} — tạo khoá ở Alibaba Cloud Model Studio "
                "(vùng Singapore) rồi thêm vào .env"
            )
        try:
            import openai
        except ImportError as exc:  # pragma: no cover
            raise ImportError("Cần cài `openai`: pip install openai") from exc
        self.endpoint = endpoint or os.environ.get(BIEN_ENDPOINT) or ENDPOINT_MAC_DINH
        self._client = openai.OpenAI(base_url=self.endpoint, api_key=khoa)
        self.max_tokens_mac_dinh = max_tokens or MAX_TOKENS_MAC_DINH
        # None hoặc "disabled" → tắt. Chỉ "adaptive" mới bật. Lưu ý: một số mô
        # hình suy nghĩ của Model Studio chỉ chạy ở chế độ streaming khi bật.
        self.bat_suy_nghi = thinking == "adaptive"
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
        tran = max_tokens or self.max_tokens_mac_dinh
        payload: list[dict[str, str]] = []
        if system:
            payload.append({"role": "system", "content": system})
        payload.extend({"role": m.role, "content": m.content} for m in messages)
        tham_so: dict[str, Any] = {
            "model": self.model,
            "temperature": self.temperature,
            "max_tokens": tran,
            "messages": payload,
            "extra_body": {"enable_thinking": self.bat_suy_nghi},
        }
        ket_qua: dict[str, Optional[str]] = {}

        def goi() -> tuple[str, dict[str, Any]]:
            response = with_retry(
                lambda: self._client.chat.completions.create(**tham_so),
                retry_on=self._retryable_exceptions,
            )
            lua_chon = response.choices[0]
            usage = getattr(response, "usage", None)
            ket_qua["stop_reason"] = getattr(lua_chon, "finish_reason", None)
            return lua_chon.message.content or "", {
                "token_in": getattr(usage, "prompt_tokens", None),
                "token_out": getattr(usage, "completion_tokens", None),
                "stop_reason": ket_qua["stop_reason"],
                "model_tra_ve": getattr(response, "model", None),
            }

        text = self._ghi_luot_goi(goi, messages=messages, system=system, max_tokens=tran)
        ly_do = ket_qua.get("stop_reason")
        if not text.strip():
            raise PhanHoiRong(
                f"Mô hình {self.model} trả về 0 ký tự chữ (finish_reason={ly_do}, "
                f"max_tokens={tran}). Nếu đã bật thinking: đặt lại "
                "thinking: disabled trong config."
            )
        if ly_do == "length":
            raise PhanHoiBiCat(
                f"Phản hồi của {self.model} bị cắt ở trần max_tokens={tran} "
                f"(đã viết {len(text)} ký tự) — tăng max_tokens của hồ sơ Qwen "
                "trong config/default.yaml."
            )
        return text
