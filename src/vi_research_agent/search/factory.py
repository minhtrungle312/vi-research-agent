from __future__ import annotations

from typing import Optional

from ..config import ScholarlyConfig, SearchConfig, load_config
from .base import SearchProvider
from .snapshot import SnapshotSearchProvider, boc_snapshot


def get_search_provider() -> SearchProvider:
    cfg = load_config()
    provider = cfg.search.provider
    snap = cfg.snapshot
    if snap.che_do == "phat_lai":
        # Phát lại không dựng nhà cung cấp thật: không cần khoá API, không
        # thể vô tình gọi mạng.
        return SnapshotSearchProvider(None, snap.thu_muc, provider, "phat_lai")
    if provider == "tavily":
        from .tavily_provider import TavilySearchProvider

        return boc_snapshot(TavilySearchProvider(), provider, snap.che_do, snap.thu_muc)
    raise ValueError(f"Search provider không hỗ trợ: {provider!r}")


def get_scholarly_provider(
    scholarly: Optional[ScholarlyConfig] = None,
) -> Optional[SearchProvider]:
    """Trả về đầu nối học thuật, hoặc None nếu tắt trong cấu hình.

    Nhận ``scholarly`` thay vì luôn tự đọc cấu hình toàn cục: orchestrator
    được tiêm ``config`` qua constructor, nên nếu factory đọc ``load_config()``
    thì một test tắt nhánh học thuật trong cfg của nó vẫn bị bật nhánh thật.

    Trả None thay vì raise khi tắt: nhánh học thuật là nguồn BỔ SUNG, lần chạy
    không có nó vẫn hợp lệ (chỉ khác ở chỗ báo cáo sẽ không có paper nào) —
    khác với provider chính, thiếu là không chạy được.
    """
    scholarly = scholarly if scholarly is not None else load_config().search.scholarly
    if not scholarly.enabled:
        return None
    if scholarly.provider == "openalex":
        from .openalex_provider import OpenAlexSearchProvider

        snap = load_config().snapshot
        return boc_snapshot(
            OpenAlexSearchProvider(
                mailto=scholarly.mailto,
                only_open_access=scholarly.only_open_access,
            ),
            "openalex",
            snap.che_do,
            snap.thu_muc,
        )
    raise ValueError(f"Scholarly provider không hỗ trợ: {scholarly.provider!r}")


def get_browser_fallback_provider(search: "Optional[SearchConfig]" = None) -> SearchProvider:
    from .browser_provider import BrowserFallbackSearchProvider
    from .cong_truy_cap import CongTruyCap

    search = search if search is not None else load_config().search
    snap = load_config().snapshot
    return boc_snapshot(
        BrowserFallbackSearchProvider(
            cong=CongTruyCap(
                ton_trong_robots=search.ton_trong_robots,
                gian_cach_giay=search.gian_cach_truy_cap_giay,
            )
        ),
        "browser_fallback",
        snap.che_do,
        snap.thu_muc,
    )
