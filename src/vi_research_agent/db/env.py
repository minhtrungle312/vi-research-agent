"""Nạp ``.env`` cho các script trong ``scripts/``.

Đặt trong package chứ không để một script import script khác: cách kia dựa
vào hành vi ngầm định "Python tự thêm thư mục của script vào ``sys.path``",
và hành vi đó tắt khi chạy với ``PYTHONSAFEPATH=1`` hoặc ``python -P``.

Không dùng ``python-dotenv``: thêm một phụ thuộc chỉ để đọc một dòng
``KEY=VALUE`` là không đáng, và ``config.py`` cũng đã tự đọc theo cách này.
"""
from __future__ import annotations

import os
from pathlib import Path


def doc_env(path: Path | str) -> list[str]:
    """Đặt các biến trong ``.env`` vào môi trường (không ghi đè biến đã có).

    Trả về danh sách cảnh báo — rỗng nghĩa là mọi thứ bình thường. Tệp không
    đọc được **không** làm script chết: biến môi trường đặt sẵn ở shell vẫn
    đủ để chạy, nên chết ở đây là chặn một đường vẫn dùng được.
    """
    path = Path(path)
    if not path.exists():
        return []
    try:
        noi_dung = path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"Không đọc được {path} ({exc}) — chỉ dùng biến môi trường có sẵn."]
    for line in noi_dung.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))
    return []
