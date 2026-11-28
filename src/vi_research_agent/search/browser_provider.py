"""SearchProvider dự phòng: truy cập trực tiếp qua trình duyệt/HTTP.

Theo Bảng 1 (proposal): một số báo điện tử/cổng thông tin trong nước chưa
được công cụ tìm kiếm hỗ trợ đầy đủ, nên tác tử cần khả năng truy cập trực
tiếp. Đây là điểm mở rộng cho "đầu nối nguồn đặc thù" — ví dụ danh sách domain
cần crawl trực tiếp, hoặc điều khiển trình duyệt headless cho trang cần
render JavaScript.

Cài đặt hiện tại dùng ``requests`` + ``BeautifulSoup`` để fetch trực tiếp một
URL đã biết (không phải tìm kiếm tự do) — dùng khi ``TavilySearchProvider``
không phủ được một domain cụ thể mà kế hoạch đã xác định cần tra cứu.
"""
from __future__ import annotations

from typing import Optional

from ..llm.retry import with_retry
from ..models.schemas import Source, SourceLanguage
from ..preprocessing.pdf_text import extract_pdf_text, is_pdf_bytes
from .base import SearchProvider
from .cong_truy_cap import USER_AGENT, CongTruyCap

# Danh sách domain đặc thù cần truy cập trực tiếp giờ nằm ở
# ``config/default.yaml -> search.direct_access_domains`` (dễ chỉnh theo
# lĩnh vực thực nghiệm mà không cần sửa code — mục 5.1 proposal), không còn
# hardcode ở đây nữa.


class BrowserFallbackSearchProvider(SearchProvider):
    """Fetch trực tiếp một URL thay vì tìm kiếm theo từ khoá.

    ``query`` ở đây được hiểu là một URL cụ thể do bước lập kế hoạch/tìm kiếm
    xác định cần truy cập trực tiếp (vd: trang không được index đầy đủ).
    ``include_domains`` không có ý nghĩa với cách fetch trực tiếp 1 URL nên
    tham số này bị bỏ qua (chỉ giữ để khớp interface ``SearchProvider``).
    """

    def __init__(
        self,
        timeout_seconds: int = 15,
        max_retry_attempts: int = 3,
        *,
        cong: Optional[CongTruyCap] = None,
    ) -> None:
        self.timeout_seconds = timeout_seconds
        self.max_retry_attempts = max_retry_attempts
        # Mặc định CÓ cổng: tải trang trực tiếp mà không xem robots.txt là
        # hành vi phải chủ động bật, không phải thứ vô tình xảy ra.
        self.cong = cong if cong is not None else CongTruyCap()

    def search(
        self,
        query: str,
        max_results: int = 1,
        *,
        include_domains: Optional[list[str]] = None,
    ) -> list[Source]:
        try:
            import requests
            from bs4 import BeautifulSoup
        except ImportError as exc:  # pragma: no cover
            raise ImportError(
                "Cần cài `requests` và `beautifulsoup4` cho browser fallback: "
                "pip install requests beautifulsoup4"
            ) from exc

        if not query.startswith("http"):
            return []
        if not self.cong.cho_phep(query):
            return []
        self.cong.cho_luot(query)

        try:
            response = with_retry(
                lambda: requests.get(
                    query,
                    timeout=self.timeout_seconds,
                    headers={"User-Agent": USER_AGENT},
                ),
                max_attempts=self.max_retry_attempts,
                retry_on=(requests.RequestException,),
            )
            response.raise_for_status()
        except requests.RequestException:
            return []

        # Nhánh PDF phải đứng TRƯỚC phần parse HTML và phải quyết định theo
        # chữ ký đầu tệp chứ không theo Content-Type: nguồn học thuật truy cập
        # mở gần như luôn là PDF, và trước khi có nhánh này thì
        # ``BeautifulSoup(response.text)`` của một PDF cho ra rỗng — nguồn lọt
        # qua bước 2 với raw_text rỗng rồi bị bộ lọc grounding bước 3 loại,
        # nên paper đúng chủ đề biến mất không dấu vết.
        if is_pdf_bytes(response.content):
            text = extract_pdf_text(response.content)
            return [
                Source(
                    url=query,
                    # PDF không có <title>; lấy dòng đầu làm tiêu đề tạm để
                    # báo cáo/UI không hiện một mục trống.
                    title=next((l for l in text.splitlines() if l.strip()), "")[:200],
                    raw_text=text,
                    language=SourceLanguage.OTHER,
                    retrieved_via="browser_fallback:pdf",
                )
            ]

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.title.string.strip() if soup.title and soup.title.string else ""
        text = " ".join(p.get_text(" ", strip=True) for p in soup.find_all("p"))

        return [
            Source(
                url=query,
                title=title,
                raw_text=text,
                language=SourceLanguage.OTHER,
                retrieved_via="browser_fallback",
            )
        ]
