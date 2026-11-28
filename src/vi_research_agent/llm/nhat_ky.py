"""Nhật ký từng lượt gọi mô hình: prompt, phản hồi thô, token, độ trễ.

Vì sao cần: một câu sai trong báo cáo cuối chỉ truy ngược được về nguyên nhân
nếu còn giữ **ngữ cảnh đã sinh ra nó**. ``runs/<run_id>.json`` chỉ giữ kết
quả đã parse; prompt và phản hồi thô thì không ở đâu cả. Khi model trả JSON
hỏng, chuỗi thô là thứ duy nhất nói được vì sao.

Ghi theo dòng (JSONL) chứ không gom vào cuối: một lần chạy hỏng giữa chừng
vẫn để lại đủ dấu vết, mà đó chính là lần chạy cần soi nhất. Mỗi dòng flush
ngay — chậm hơn không đáng kể so với một lượt gọi API.

Tệp đi cạnh log lần chạy (``runs/<run_id>.llm.jsonl``) và được
``scripts/import_run.py`` nạp vào bảng ``llm_call``.
"""
from __future__ import annotations

import json
import threading
from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator, Optional

_BOI_CANH: ContextVar[dict[str, Any]] = ContextVar("boi_canh_llm", default={})
"""Bước pipeline / nhánh kế hoạch đang chạy.

Đặt bằng contextvar thay vì tham số hàm vì ngược lại thì mọi hàm bước phải
mang thêm một tham số chỉ để phục vụ nhật ký — nhiễu chữ ký ở chỗ không liên
quan tới logic.
"""


@contextmanager
def boi_canh(**gia_tri: Any) -> Iterator[None]:
    """Gắn thêm thông tin vào mọi lượt gọi mô hình bên trong khối.

    Dùng ở orchestrator: ``with boi_canh(buoc=3, sub_query_id=sq.id):``.
    Không có nhật ký thì đây là no-op gần như miễn phí.
    """
    token = _BOI_CANH.set({**_BOI_CANH.get(), **gia_tri})
    try:
        yield
    finally:
        _BOI_CANH.reset(token)


def boi_canh_hien_tai() -> dict[str, Any]:
    return dict(_BOI_CANH.get())


class NhatKyLLM:
    """Ghi JSONL, một dòng một lượt gọi. An toàn khi nhiều luồng cùng ghi."""

    def __init__(self, path: Path | str) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.Lock()
        self._dem = 0

    @classmethod
    def cho_run(cls, runs_dir: Path | str, run_id: str) -> "NhatKyLLM":
        return cls(Path(runs_dir) / f"{run_id}.llm.jsonl")

    def id_moi(self, run_id: str) -> str:
        with self._lock:
            self._dem += 1
            return f"{run_id}-l{self._dem:05d}"

    def ghi(self, record: dict[str, Any]) -> None:
        record.setdefault("at", datetime.now(timezone.utc).isoformat())
        dong = json.dumps(record, ensure_ascii=False)
        with self._lock:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(dong + "\n")
                f.flush()


class NhatKyBoNho(NhatKyLLM):
    """Bản trong bộ nhớ cho test — không chạm đĩa."""

    def __init__(self) -> None:  # noqa: D107 - xem lớp cha
        self.path = Path("(bo-nho)")
        self._lock = threading.Lock()
        self._dem = 0
        self.ban_ghi: list[dict[str, Any]] = []

    def ghi(self, record: dict[str, Any]) -> None:
        record.setdefault("at", datetime.now(timezone.utc).isoformat())
        with self._lock:
            self.ban_ghi.append(record)


def gan_nhat_ky_cho(
    clients: dict[str, Any],
    nhat_ky: NhatKyLLM,
    run_id: str,
    providers: Optional[dict[str, str]] = None,
) -> None:
    """Gắn nhật ký cho nhiều client cùng lúc: ``{"report_llm": client, ...}``."""
    providers = providers or {}
    for vai_tro, client in clients.items():
        if client is None:
            continue
        client.gan_nhat_ky(
            nhat_ky,
            vai_tro=vai_tro,
            run_id=run_id,
            provider=providers.get(vai_tro, ""),
        )
