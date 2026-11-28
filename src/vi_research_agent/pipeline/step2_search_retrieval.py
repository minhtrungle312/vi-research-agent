"""Bước 2 — Tìm kiếm và truy hồi, lặp nhiều vòng có kiểm soát.

Bảng 1 (proposal, trục 'Luồng công việc'): "Động nhưng có kiểm soát: đặt cả
giới hạn trên về số bước và mức tối thiểu về số truy vấn" — vì "nguồn tiếng
Việt phân mảnh và chất lượng không đồng đều, cần buộc tác tử thăm dò đủ
rộng, đồng thời chặn vòng lặp làm tăng chi phí."

Bảng 1 (trục 'Động cơ tìm kiếm') cũng yêu cầu "kết hợp API tìm kiếm với
trình duyệt và đầu nối cho nguồn đặc thù" — cài đặt ở đây thực hiện 3 nguồn
bổ sung cho nhau, không phải "dùng cái sau khi cái trước thất bại":
  1. Tìm kiếm thường cho từng truy vấn đã lập kế hoạch.
  2. Tìm kiếm GIỚI HẠN vào ``direct_access_domains`` (Tavily ``include_domains``)
     — bắt các báo/cổng thông tin trong nước có thể bị chìm trong kết quả
     tìm kiếm không giới hạn domain.
  3. Fetch trực tiếp từng URL trong ``known_direct_urls`` qua trình duyệt
     (bất kể 2 bước trên có ra kết quả hay không).
  4. Đầu nối học thuật (OpenAlex) cho cùng tập truy vấn — bổ sung 2026-09-16.
     Ba nguồn trên đều đi qua tìm kiếm web, mà tìm kiếm web gần như không trả
     về công bố khoa học; trong khi mục 1 proposal lấy chính việc tài liệu
     khoa học mới phần lớn bằng tiếng Anh (Amano và cộng sự, 2023) làm động
     lực cho luận văn.
  5. Nâng tóm tắt lên toàn văn cho paper truy cập mở (tải PDF, có trần).
"""
from __future__ import annotations

import logging

from typing import NamedTuple, Optional

from ..config import WorkflowLimits
from ..models.schemas import ResearchPlan, Source, SourceType, TruyVanDaPhat
from ..search.base import SearchProvider
from .step_budget import StepBudget
from ..llm.han_muc import la_loi_het_han_muc

logger = logging.getLogger(__name__)



class KetQuaTimKiem(NamedTuple):
    """Kết quả bước 2.

    Giữ dạng tuple (thay vì một model mới) để mọi chỗ gọi cũ ``sources,
    issued = ...`` chỉ phải thêm một biến, không phải viết lại. ``queries_issued``
    luôn bằng ``len(nhat_ky)`` — giữ cả hai vì con số dùng để đối chiếu ngân
    sách, còn nhật ký dùng cho mục phương pháp của báo cáo.
    """

    sources: list[Source]
    """Nguồn MỚI của lần gọi này — đã loại những URL nằm trong ``known_urls``."""
    queries_issued: int
    nhat_ky: list[TruyVanDaPhat]


def search_and_retrieve(
    plan: ResearchPlan,
    search_provider: SearchProvider,
    limits: WorkflowLimits,
    *,
    max_results_per_query: int = 8,
    browser_fallback: Optional[SearchProvider] = None,
    direct_access_domains: Optional[list[str]] = None,
    known_direct_urls: Optional[list[str]] = None,
    known_urls: Optional[set[str]] = None,
    scholarly_provider: Optional[SearchProvider] = None,
    scholarly_max_results: int = 5,
    fetch_fulltext: bool = False,
    max_fulltext_fetches: int = 0,
    step_budget: Optional[StepBudget] = None,
    vong: int = 1,
    ap_dung_san: bool = True,
) -> "KetQuaTimKiem":
    """Trả về ``KetQuaTimKiem`` (nguồn mới, số truy vấn đã phát, nhật ký).

    ``known_urls``: tập URL người gọi ĐÃ CÓ từ trước. Hàm chỉ trả về nguồn
    chưa nằm trong tập đó. Bắt buộc phải truyền vào khi gọi bước 2 nhiều vòng
    cho cùng một lần chạy: nếu không, vòng sau thu lại đúng các URL cũ dưới
    ``Source.id`` mới, đồ thị phụ thuộc coi chúng là nguồn độc lập và EEC
    phồng lên.

    Sàn tối thiểu (``limits.min_queries``): nếu số truy vấn con trong kế
    hoạch ít hơn sàn này, các truy vấn ưu tiên cao nhất được lặp lại thành
    biến thể (nối thêm gợi ý lĩnh vực) để buộc tác tử thăm dò đủ rộng thay vì
    dừng sớm chỉ vì kế hoạch ban đầu ngắn.

    ``step_budget`` (nếu truyền): mỗi truy vấn/URL phát ra tiêu tốn 1 bước;
    khi hết ngân sách, hàm dừng phát thêm truy vấn và trả về những gì đã thu
    thập được — KHÔNG raise (đây là điểm dừng hợp tác; ``StepBudget.consume``
    vẫn raise nếu lỡ bị gọi vượt trần, làm lưới an toàn cuối cùng).
    """
    ordered = sorted(plan.sub_queries, key=lambda sq: sq.priority)
    if not ordered:
        return KetQuaTimKiem([], 0, [])

    queries_to_run: list[str] = [sq.text for sq in ordered]
    # Sàn truy vấn là sàn của CẢ lần chạy, không phải của từng vòng: vòng 2
    # trở đi chỉ tìm đúng những truy vấn đã được viết lại cho nhánh còn
    # thiếu, nhân bản thêm ở đó chỉ làm loãng và tốn ngân sách.
    them = 0
    if ap_dung_san:
        # Biến thể để lấp cho đủ sàn, LOẠI TRÙNG. Bản trước lấy
        # ordered[i % len(ordered)] rồi nối cùng một hậu tố, nên kế hoạch chỉ
        # có một truy vấn con thì sàn 4 sinh ra ba truy vấn y hệt nhau — ba
        # lệnh gọi API trả về đúng cùng một kết quả, tốn tiền thật.
        hau_to = [plan.domain_hint or "", "số liệu", "báo cáo", "thống kê"]
        while len(queries_to_run) < limits.min_queries and them < len(ordered) * len(hau_to):
            extra = ordered[them % len(ordered)]
            phan = hau_to[(them // len(ordered)) % len(hau_to)]
            ung_vien = f"{extra.text} {phan}".strip()
            them += 1
            if ung_vien not in queries_to_run:
                queries_to_run.append(ung_vien)

    seen_urls: set[str] = set(known_urls or ())
    collected: list[Source] = []
    queries_issued = 0
    nhat_ky: list[TruyVanDaPhat] = []

    def _budget_exhausted() -> bool:
        return step_budget is not None and step_budget.exhausted

    def _record_query(loai: str, noi_dung: str, so_nguon_truoc: int) -> None:
        nonlocal queries_issued
        queries_issued += 1
        nhat_ky.append(
            TruyVanDaPhat(
                loai=loai,
                noi_dung=noi_dung,
                so_nguon_moi=len(collected) - so_nguon_truoc,
                vong=vong,
                loi=loi_cuoi[0],
            )
        )
        loi_cuoi[0] = None
        if step_budget is not None:
            step_budget.consume(1)

    def _goi(loai: str, noi_dung: str, fn) -> list[Source]:
        """Gọi một provider; lỗi KHÔNG làm vỡ cả lần chạy (L5/L6, 11/11/2026).

        Trước đây một lỗi Tavily (mạng, 5xx sau khi đã thử lại) hay thiếu
        ``pypdfium2`` khi tải PDF ném thẳng lên orchestrator và mất cả lần
        chạy (~$0,25 ở đợt hàng loạt). Nay truy vấn đó trả 0 nguồn, lỗi ghi vào
        ``TruyVanDaPhat.loi``. NGOẠI LỆ: hết hạn mức/hết tiền vẫn ném lên để
        chạy hàng loạt dừng cả đợt (llm/han_muc.py) — đi tiếp lúc đó chỉ sinh ra
        các lần chạy thiếu nguồn mà trông như bình thường.
        """
        try:
            return list(fn() or [])
        except Exception as exc:  # noqa: BLE001 — cố ý bắt rộng, xem docstring
            if la_loi_het_han_muc(exc):
                raise
            loi_cuoi[0] = f"{type(exc).__name__}: {str(exc)[:200]}"
            logger.warning("Bước 2: %s %r lỗi, bỏ qua — %s", loai, noi_dung[:80], loi_cuoi[0])
            return []

    loi_cuoi: list[Optional[str]] = [None]

    def _add_sources(sources: list[Source]) -> None:
        for source in sources:
            if source.url and source.url not in seen_urls:
                seen_urls.add(source.url)
                collected.append(source)

    # (1) Tìm kiếm thường cho từng truy vấn đã lập kế hoạch.
    for query_text in queries_to_run:
        if _budget_exhausted():
            return KetQuaTimKiem(collected, queries_issued, nhat_ky)
        _truoc = len(collected)
        _add_sources(_goi("tim_kiem", query_text, lambda: search_provider.search(
            query_text, max_results=max_results_per_query)))
        _record_query("tim_kiem", query_text, _truoc)

    # (2) Kết hợp thêm tìm kiếm giới hạn domain đặc thù, nếu có cấu hình.
    if direct_access_domains:
        for query_text in queries_to_run:
            if _budget_exhausted():
                return KetQuaTimKiem(collected, queries_issued, nhat_ky)
            _truoc = len(collected)
            _add_sources(_goi("tim_kiem_domain", query_text, lambda: search_provider.search(
                query_text,
                max_results=max_results_per_query,
                include_domains=direct_access_domains,
            )))
            _record_query("tim_kiem_domain", query_text, _truoc)

    # (3) Fetch trực tiếp các URL biết trước, bất kể (1)/(2) có kết quả hay không.
    if known_direct_urls and browser_fallback is not None:
        for url in known_direct_urls:
            if _budget_exhausted():
                return KetQuaTimKiem(collected, queries_issued, nhat_ky)
            _truoc = len(collected)
            _add_sources(_goi("url_truc_tiep", url, lambda: browser_fallback.search(url)))
            _record_query("url_truc_tiep", url, _truoc)

    # (4) Nguồn học thuật. Phát NGUYÊN VĂN cả truy vấn tiếng Việt và tiếng Anh
    # do bước 1 sinh ra, không dịch rồi bỏ bản tiếng Việt: đo trên OpenAlex
    # (2026-09-16, chủ đề CBAM/thép) cho thấy truy vấn tiếng Việt chỉ trả 29
    # kết quả so với 1330 của truy vấn tiếng Anh, NHƯNG các kết quả tiếng Việt
    # đứng đầu là paper tiếng Việt đúng chủ đề và không xuất hiện trong tập
    # tiếng Anh — hai tập bổ sung nhau. Prompt bước 1 đã yêu cầu sẵn ít nhất
    # một truy vấn tiếng Anh, nên tập truy vấn ở đây vốn đã gồm cả hai thứ
    # tiếng.
    if scholarly_provider is not None:
        for query_text in queries_to_run:
            if _budget_exhausted():
                return KetQuaTimKiem(collected, queries_issued, nhat_ky)
            _truoc = len(collected)
            _add_sources(_goi("hoc_thuat", query_text, lambda: scholarly_provider.search(
                query_text, max_results=scholarly_max_results)))
            _record_query("hoc_thuat", query_text, _truoc)

    # (5) Nâng tóm tắt lên toàn văn cho nguồn học thuật có PDF truy cập mở.
    #
    # Sửa TẠI CHỖ chứ không thêm nguồn mới, dù PDF nằm ở URL khác trang đích:
    # thêm mới sẽ biến MỘT công bố thành HAI nguồn trong tập bằng chứng, và
    # chỉ số EEC sẽ đếm chúng thành hai quan sát độc lập về cùng một nội dung
    # — sai ở đúng đại lượng trung tâm của luận văn. Tín hiệu trùng lặp cùng
    # ngôn ngữ có thể bắt lại được cặp này, nhưng dựa vào nó để sửa một lỗi
    # đếm mà mình tự tạo ra là lấy heuristic che cho lỗi thiết kế.
    if fetch_fulltext and browser_fallback is not None and max_fulltext_fetches > 0:
        upgraded = 0
        for source in collected:
            if upgraded >= max_fulltext_fetches or _budget_exhausted():
                break
            if source.source_type is not SourceType.SCHOLARLY or not source.fulltext_url:
                continue
            fetched = _goi("toan_van", source.fulltext_url,
                           lambda: browser_fallback.search(source.fulltext_url))
            _record_query("toan_van", source.fulltext_url, len(collected))
            upgraded += 1
            if not fetched:
                continue
            full_text = fetched[0].raw_text.strip()
            # Chỉ thay khi toàn văn DÀI HƠN tóm tắt: PDF scan ảnh, trang chặn
            # bot, hoặc PDF chỉ có trang bìa đều trả về văn bản ngắn/rỗng, và
            # ghi đè bằng thứ đó là đánh mất tóm tắt đang dùng được.
            if len(full_text) > len(source.raw_text):
                source.raw_text = full_text
                source.retrieved_via = "connector:openalex+pdf"

    # MỌI lần phát đều lỗi (thường là mất mạng / khoá sai): không nuốt — đi
    # tiếp sẽ ra báo cáo rỗng trông như bình thường. Lỗi lẻ tẻ thì đã bỏ qua ở _goi.
    loi = [t for t in nhat_ky if t.loi]
    if nhat_ky and len(loi) == len(nhat_ky):
        raise RuntimeError(f"Bước 2: cả {len(loi)} truy vấn đều lỗi — lỗi cuối: {loi[-1].loi}")
    return KetQuaTimKiem(collected, queries_issued, nhat_ky)
