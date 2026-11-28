"""Cổng truy cập lịch sự: robots.txt + giãn nhịp theo từng máy chủ.

Đề cương §6.7.3 cam kết tuân thủ robots.txt và giới hạn tần suất truy cập.
Chỉ áp cho chỗ agent TỰ tải trang (``BrowserFallbackSearchProvider``); Tavily
và OpenAlex là API có điều khoản và giới hạn riêng.

Xử lý robots.txt theo RFC 9309 §2.3.1:

* 2xx  → phân tích và áp dụng;
* 4xx  → coi như không có robots.txt, được phép tải;
* 5xx hoặc không kết nối được → coi như CẤM toàn bộ máy chủ trong lần chạy
  này. Không phải "cho qua": máy chủ đang lỗi là lúc tệ nhất để tải thêm.

Giãn nhịp: giữa hai lần tải cùng một máy chủ phải cách nhau ít nhất
``gian_cach_giay`` hoặc ``Crawl-delay`` của robots.txt nếu lớn hơn (có trần,
để một giá trị lạ như ``Crawl-delay: 3600`` không treo cả lần chạy — gặp giá
trị vượt trần thì bỏ qua máy chủ đó thay vì chờ).
"""
from __future__ import annotations

import logging
import time
from typing import Callable, Optional
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

logger = logging.getLogger(__name__)

# Token cho robots.txt và User-Agent: phải trùng nhau thì quản trị trang mới
# chặn/cho phép được đúng agent này. Không giả trình duyệt.
TEN_AGENT = "vi-research-agent"
USER_AGENT = f"{TEN_AGENT}/0.1 (nghien cuu hoc thuat; tuan thu robots.txt)"

# (mã trạng thái, nội dung) — None khi không kết nối được.
TaiRobots = Callable[[str], Optional[tuple[int, str]]]


def _tai_robots_bang_requests(url: str, timeout: float = 10.0) -> Optional[tuple[int, str]]:
    try:
        import requests

        r = requests.get(url, timeout=timeout, headers={"User-Agent": USER_AGENT})
        return r.status_code, r.text
    except Exception:  # noqa: BLE001 — mọi lỗi mạng đều là "không kết nối được"
        return None


class CongTruyCap:
    def __init__(
        self,
        *,
        ton_trong_robots: bool = True,
        gian_cach_giay: float = 1.0,
        tran_crawl_delay_giay: float = 30.0,
        tai_robots: Optional[TaiRobots] = None,
        dong_ho: Callable[[], float] = time.monotonic,
        ngu: Callable[[float], None] = time.sleep,
    ) -> None:
        self.ton_trong_robots = ton_trong_robots
        self.gian_cach_giay = gian_cach_giay
        self.tran_crawl_delay_giay = tran_crawl_delay_giay
        self._tai_robots = tai_robots or _tai_robots_bang_requests
        self._dong_ho = dong_ho
        self._ngu = ngu
        # host → parser; None = cấm toàn bộ (robots.txt 5xx / không kết nối).
        self._robots: dict[str, Optional[RobotFileParser]] = {}
        self._lan_cuoi: dict[str, float] = {}
        self.bi_chan: list[tuple[str, str]] = []
        """(url, lý do) của các URL không tải — để UI/nhật ký nói được vì sao
        một nguồn biết trước không xuất hiện."""

    @staticmethod
    def _goc(url: str) -> tuple[str, str]:
        p = urlparse(url)
        return p.netloc.lower(), f"{p.scheme}://{p.netloc}"

    def _parser(self, url: str) -> Optional[RobotFileParser]:
        host, goc = self._goc(url)
        if host not in self._robots:
            kq = self._tai_robots(f"{goc}/robots.txt")
            if kq is None or kq[0] >= 500:
                self._robots[host] = None
            else:
                rp = RobotFileParser()
                if 200 <= kq[0] < 300:
                    rp.parse(kq[1].splitlines())
                else:  # 4xx: không có robots.txt
                    rp.parse([])
                self._robots[host] = rp
        return self._robots[host]

    def _gian_cach(self, url: str) -> float:
        rp = self._robots.get(self._goc(url)[0])
        tre = rp.crawl_delay(TEN_AGENT) if rp is not None else None
        return max(self.gian_cach_giay, float(tre or 0.0))

    def cho_phep(self, url: str) -> bool:
        """Được tải ``url`` không. Ghi lý do vào ``bi_chan`` nếu không."""
        if not self.ton_trong_robots:
            return True
        rp = self._parser(url)
        if rp is None:
            self.bi_chan.append((url, "robots.txt lỗi máy chủ hoặc không kết nối được"))
            return False
        if not rp.can_fetch(TEN_AGENT, url):
            self.bi_chan.append((url, "robots.txt không cho phép"))
            return False
        if self._gian_cach(url) > self.tran_crawl_delay_giay:
            self.bi_chan.append((url, f"Crawl-delay vượt trần {self.tran_crawl_delay_giay:g}s"))
            return False
        return True

    def cho_luot(self, url: str) -> None:
        """Chờ cho đủ giãn cách với lần tải trước cùng máy chủ, rồi đánh dấu."""
        host = self._goc(url)[0]
        cach = self._gian_cach(url)
        truoc = self._lan_cuoi.get(host)
        if truoc is not None:
            con = cach - (self._dong_ho() - truoc)
            if con > 0:
                self._ngu(con)
        self._lan_cuoi[host] = self._dong_ho()
