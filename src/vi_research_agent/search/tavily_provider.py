"""SearchProvider dùng Tavily API — nhà cung cấp tìm kiếm mặc định.

Yêu cầu biến môi trường ``TAVILY_API_KEY`` (xem .env.example).
"""
from __future__ import annotations

from typing import Optional

from ..llm.retry import with_retry
from ..models.schemas import Source, SourceLanguage
from ..preprocessing.ngon_ngu import nhan_dien_ngon_ngu
from .base import SearchProvider
from .ngay_dang import doc_ngay_api


def _guess_language(text: str) -> SourceLanguage:
    """Nhãn ngôn ngữ cấp TRANG khi Tavily không trả metadata ngôn ngữ.

    Trước 07/11/2026: "có ký tự Việt nào thì vi, không thì other" trên toàn
    trang — trang tiếng Anh có tên tác giả Việt thành ``vi``, trang tiếng Anh
    thuần thành ``other``. Nay xét 4000 ký tự đầu bằng bộ nhận diện theo tỷ
    lệ. Bước 4 dùng ngôn ngữ của từng ĐOẠN TRÍCH, nhãn này chỉ là dự phòng.
    """
    return nhan_dien_ngon_ngu((text or "")[:4000])


class TavilySearchProvider(SearchProvider):
    def __init__(self) -> None:
        try:
            from tavily import TavilyClient
        except ImportError as exc:  # pragma: no cover
            raise ImportError(
                "Cần cài `tavily-python`: pip install tavily-python"
            ) from exc
        self._client = TavilyClient()  # đọc TAVILY_API_KEY từ biến môi trường

    def search(
        self,
        query: str,
        max_results: int = 8,
        *,
        include_domains: Optional[list[str]] = None,
        exclude_domains: Optional[list[str]] = None,
    ) -> list[Source]:
        response = with_retry(
            lambda: self._client.search(
                query=query,
                max_results=max_results,
                include_raw_content=True,
                include_domains=include_domains or [],
                # TN3 (14/11/2026): chặn các báo gốc của ViFactCheck để tránh lộ đáp án.
                exclude_domains=exclude_domains or [],
            )
        )
        sources: list[Source] = []
        for item in response.get("results", []):
            content = item.get("raw_content") or item.get("content") or ""
            sources.append(
                Source(
                    url=item.get("url", ""),
                    title=item.get("title", ""),
                    raw_text=content,
                    language=_guess_language(content or item.get("title", "")),
                    retrieved_via="search_api",
                    # Tavily chỉ trả published_date ở một số kết quả (chủ yếu
                    # topic news). Không có thì search/ngay_dang.py tự tìm.
                    published_at=doc_ngay_api(item.get("published_date")),
                )
            )
        return sources
