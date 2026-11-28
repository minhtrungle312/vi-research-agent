"""Tiện ích retry với exponential backoff cho lệnh gọi API (LLM/search).

Dùng chung cho mọi provider để không mỗi client phải tự cài lại logic thử
lại khi gặp lỗi tạm thời (rate limit, timeout mạng...). Cố tình đặt ở
``llm/`` (không phải ``search/``) để tránh phụ thuộc vòng — ``search``
providers vẫn import được từ đây, ngược lại thì không.
"""
from __future__ import annotations

import re
import time
from typing import Callable, Optional, TypeVar

T = TypeVar("T")

TRAN_CHO_SERVER_GIAY = 120.0
"""Chờ tối đa ngần này giây theo yêu cầu của server. Lớn hơn thì coi như hạn
mức theo ngày/giờ đã cạn — chờ cũng vô ích, để lỗi đi tiếp."""

_MAU_CHO = (
    re.compile(r'"?retryDelay"?\s*[:=]\s*"?(\d+(?:\.\d+)?)s', re.I),   # Gemini: "retryDelay": "54s"
    re.compile(r"retry (?:in|after) (\d+(?:\.\d+)?)\s*(?:s\b|sec|second)", re.I),  # "Please retry in 54.3s"
    re.compile(r"try again in (\d+(?:\.\d+)?)\s*(?:s\b|sec|second)", re.I),
)


def thoi_gian_cho_server(exc: BaseException) -> Optional[float]:
    """Số giây server yêu cầu chờ trước khi gọi lại, nếu đọc được.

    Thứ tự: header ``Retry-After`` (giây) của response kèm theo lỗi SDK, rồi
    các mẫu trong thông điệp lỗi. Gặp thật 07/11/2026: gói miễn phí Gemini trả
    429 kèm ``retryDelay: 54s`` trong khi backoff cũ chỉ chờ 1 s rồi 2 s — cả
    ba lần thử rơi vào cùng một phút bị chặn và cả lần chạy vỡ.
    """
    resp = getattr(exc, "response", None)
    headers = getattr(resp, "headers", None)
    if headers is not None:
        try:
            v = headers.get("retry-after") or headers.get("Retry-After")
        except Exception:
            v = None
        if v:
            try:
                return float(v)
            except ValueError:
                pass
    text = str(exc)
    body = getattr(exc, "body", None)
    if body is not None:
        text += " " + str(body)
    for mau in _MAU_CHO:
        m = mau.search(text)
        if m:
            return float(m.group(1))
    return None


def with_retry(
    fn: Callable[[], T],
    *,
    max_attempts: int = 3,
    base_delay_seconds: float = 1.0,
    retry_on: tuple[type[BaseException], ...] = (Exception,),
    sleep_fn: Optional[Callable[[float], None]] = None,
    tran_cho_server: float = TRAN_CHO_SERVER_GIAY,
) -> T:
    """Gọi ``fn()``, thử lại tối đa ``max_attempts`` lần với backoff x2 mỗi lần.

    ``retry_on`` mặc định bắt mọi ``Exception`` — lỗi mạng/rate-limit của
    từng SDK (Anthropic/OpenAI/Tavily) có kiểu riêng và không đáng để liệt kê
    hết ở đây; đánh đổi là một lỗi không-nên-thử-lại (vd: sai tham số) cũng
    sẽ bị thử lại vô ích tối đa ``max_attempts`` lần trước khi raise — chấp
    nhận được vì ``max_attempts`` mặc định nhỏ (3).

    ``sleep_fn`` cho phép test thay ``time.sleep`` bằng hàm giả để không phải
    chờ thật.

    Nếu lỗi mang thời gian chờ do server yêu cầu (``thoi_gian_cho_server``),
    chờ ``max(backoff, yêu cầu + 1 s)``. Yêu cầu vượt ``tran_cho_server`` thì
    không thử lại nữa: đó là hạn mức dài hạn, không phải giới hạn theo phút.
    """
    sleep = sleep_fn or time.sleep
    last_exc: Optional[BaseException] = None
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except retry_on as exc:
            last_exc = exc
            if attempt == max_attempts:
                break
            cho = base_delay_seconds * (2 ** (attempt - 1))
            yeu_cau = thoi_gian_cho_server(exc)
            if yeu_cau is not None:
                if yeu_cau > tran_cho_server:
                    break
                cho = max(cho, yeu_cau + 1.0)
            sleep(cho)
    assert last_exc is not None
    raise last_exc
