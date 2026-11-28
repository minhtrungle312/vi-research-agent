"""Ghi / phát lại kết quả tìm kiếm — snapshot đóng băng (đề cương §6.7.2).

Web thay đổi từng ngày, nên hai lần chạy cùng câu hỏi cách nhau một tuần sẽ
thấy tập nguồn khác nhau, và mọi so sánh giữa cấu hình (ablation, TN4) lẫn
giữa các lần lặp trở nên vô nghĩa. Lớp bọc này đóng băng tầng NGUỒN:

* ``ghi``      — gọi nhà cung cấp thật, lưu kết quả (kèm toàn văn, thời điểm
                 truy xuất, SHA-256 của toàn văn) theo khoá của lời gọi;
* ``phat_lai`` — KHÔNG gọi mạng; đọc từ snapshot. Lời gọi chưa có trong
                 snapshot trả rỗng và được ghi vào ``thieu`` — không lặng lẽ
                 gọi mạng, vì như thế snapshot không còn đóng băng;
* ``tat``      — đi thẳng tới nhà cung cấp.

Chỉ đóng băng nguồn. Đầu ra của mô hình ngôn ngữ vẫn có thể khác giữa các lần
chạy — đó là biến thiên mà thiết kế "3 lần chạy mỗi cấu hình" đo, còn biến
thiên do web thay đổi thì phải loại ra.

Lợi ích phụ cho phát triển: chạy lại một câu hỏi ở chế độ ``phat_lai`` không
tốn lượt gọi API tìm kiếm.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Literal, Optional

from ..models.schemas import Source
from .base import SearchProvider

CheDo = Literal["tat", "ghi", "phat_lai"]


def sha256_van_ban(text: str) -> str:
    return hashlib.sha256((text or "").encode("utf-8")).hexdigest()


def khoa_loi_goi(
    ten: str, query: str, max_results: int, include_domains: Optional[list[str]]
) -> str:
    """Khoá xác định cho một lời gọi. ``include_domains`` được sắp xếp để thứ
    tự trong config không đổi khoá."""
    goc = json.dumps(
        [ten, query, int(max_results), sorted(include_domains or [])], ensure_ascii=False
    )
    return hashlib.sha256(goc.encode("utf-8")).hexdigest()[:32]


class SnapshotSearchProvider(SearchProvider):
    def __init__(
        self, inner: Optional[SearchProvider], thu_muc: Path | str, ten: str, che_do: CheDo
    ) -> None:
        if che_do == "ghi" and inner is None:
            raise ValueError("Chế độ 'ghi' cần nhà cung cấp thật.")
        self.inner = inner
        self.thu_muc = Path(thu_muc) / ten
        self.ten = ten
        self.che_do = che_do
        self.thieu: list[str] = []
        """Truy vấn gặp ở chế độ phát lại mà snapshot không có."""

    def _tep(self, khoa: str) -> Path:
        return self.thu_muc / f"{khoa}.json"

    def search(
        self,
        query: str,
        max_results: int = 8,
        *,
        include_domains: Optional[list[str]] = None,
    ) -> list[Source]:
        if self.che_do == "tat":
            return self.inner.search(query, max_results, include_domains=include_domains)

        khoa = khoa_loi_goi(self.ten, query, max_results, include_domains)
        tep = self._tep(khoa)

        if self.che_do == "phat_lai":
            if not tep.exists():
                self.thieu.append(query)
                return []
            du_lieu = json.loads(tep.read_text(encoding="utf-8"))
            nguon = [Source.model_validate(s) for s in du_lieu["sources"]]
            # Kiểm băm: tệp snapshot bị sửa tay thì phải biết, không phải
            # lặng lẽ chạy thực nghiệm trên dữ liệu đã đổi.
            for s, bam in zip(nguon, du_lieu.get("sha256") or []):
                if sha256_van_ban(s.raw_text or "") != bam:
                    raise ValueError(f"Snapshot bị thay đổi sau khi ghi: {tep} ({s.url})")
            return nguon

        # ghi
        nguon = self.inner.search(query, max_results, include_domains=include_domains)
        self.thu_muc.mkdir(parents=True, exist_ok=True)
        tep.write_text(
            json.dumps(
                {
                    "provider": self.ten,
                    "query": query,
                    "max_results": max_results,
                    "include_domains": sorted(include_domains or []),
                    "ghi_luc": datetime.now(timezone.utc).isoformat(),
                    "sources": [s.model_dump(mode="json") for s in nguon],
                    "sha256": [sha256_van_ban(s.raw_text or "") for s in nguon],
                },
                ensure_ascii=False,
                indent=1,
            ),
            encoding="utf-8",
        )
        return nguon


def boc_snapshot(
    inner: Optional[SearchProvider], ten: str, che_do: CheDo, thu_muc: Path | str
) -> Optional[SearchProvider]:
    """Bọc ``inner`` nếu chế độ khác ``tat``. Nhà cung cấp đang tắt (None) giữ
    nguyên là tắt ở mọi chế độ — phát lại không được bật lại một nhánh mà cấu
    hình của lần chạy đã tắt."""
    if che_do == "tat" or inner is None:
        return inner
    return SnapshotSearchProvider(inner, thu_muc, ten, che_do)
