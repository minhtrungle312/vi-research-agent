"""Interface tìm kiếm chung.

Bảng 1 (proposal, trục 'Động cơ tìm kiếm') yêu cầu kết hợp API tìm kiếm với
trình duyệt và đầu nối cho nguồn đặc thù, vì một số báo điện tử/cổng thông
tin trong nước chưa được công cụ tìm kiếm lập chỉ mục đầy đủ. Interface này
cho phép ``pipeline/step2_search_retrieval.py`` gọi nhiều ``SearchProvider``
(vd: Tavily rồi fallback sang browser) mà không cần biết chi tiết từng cái.
"""
from __future__ import annotations

import abc
from typing import Optional

from ..models.schemas import Source


class SearchProvider(abc.ABC):
    @abc.abstractmethod
    def search(
        self,
        query: str,
        max_results: int = 8,
        *,
        include_domains: Optional[list[str]] = None,
    ) -> list[Source]:
        """Trả về danh sách Source cho một truy vấn. Không raise khi không có
        kết quả — trả về list rỗng để orchestrator tự quyết định fallback.

        ``include_domains``: giới hạn kết quả về các domain cho trước (Bảng 1,
        trục 'Động cơ tìm kiếm' — dùng để ưu tiên báo/cổng thông tin trong
        nước có thể chưa được index đầy đủ khi tìm không giới hạn domain).
        Cài đặt không hỗ trợ tham số này (vd: browser fallback fetch URL trực
        tiếp) có thể bỏ qua nó một cách an toàn.
        """
        raise NotImplementedError
