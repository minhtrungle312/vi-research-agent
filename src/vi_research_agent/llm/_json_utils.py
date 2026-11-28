"""Tiện ích parse JSON dùng chung cho các LLMClient (không phải public API)."""
from __future__ import annotations

import json
import re
from typing import Any

_JSON_BLOCK_RE = re.compile(r"```(?:json)?\s*(\{.*\}|\[.*\])\s*```", re.DOTALL)


def extract_json(text: str) -> dict[str, Any]:
    """Model đôi khi bọc JSON trong code fence hoặc thêm lời dẫn — cố gắng
    khoan dung khi parse thay vì bắt buộc model luôn trả JSON thuần."""
    match = _JSON_BLOCK_RE.search(text)
    payload = match.group(1) if match else text.strip()
    return json.loads(payload)
