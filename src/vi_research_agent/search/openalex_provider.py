"""Đầu nối nguồn học thuật qua OpenAlex.

Bảng 1 (proposal, trục "Động cơ tìm kiếm") yêu cầu "kết hợp API tìm kiếm với
trình duyệt và đầu nối cho nguồn đặc thù". Công bố khoa học là nguồn đặc thù
quan trọng nhất còn thiếu: mục 1 proposal lấy chính việc "một phần lớn tài
liệu khoa học mới được công bố bằng tiếng Anh" (Amano và cộng sự, 2023) làm
động lực, nhưng tầng tìm kiếm web tổng quát gần như không trả về paper — và
khi có trả về thì thường là URL PDF mà bộ fetch HTML không đọc được, nên bằng
chứng bị bộ lọc grounding ở bước 3 loại sạch mà không để lại dấu vết.

Vì sao OpenAlex chứ không phải Google Scholar hay Crossref:
  - Scholar không có API công khai.
  - Crossref có danh mục tham khảo nhưng phần lớn bản ghi thiếu tóm tắt, mà
    không có văn bản thì bước 3 không rút được câu dẫn nào.
  - OpenAlex có ``abstract_inverted_index`` (dựng lại được tóm tắt),
    ``best_oa_location.pdf_url`` (toàn văn truy cập mở) và
    ``referenced_works`` — thứ cuối cùng cho phép sinh cạnh phụ thuộc TƯỜNG
    MINH giữa hai công bố, khác hẳn các tín hiệu heuristic còn lại của đồ thị.

Ghi chú đo được (2026-09-16, cùng chủ đề CBAM/thép):
truy vấn tiếng Việt trả 29 kết quả, truy vấn tiếng Anh trả 1330 — nhưng top
kết quả tiếng Việt là paper tiếng Việt đúng chủ đề, không xuất hiện trong tập
tiếng Anh. Toàn kho có 81.515 bản ghi gắn ``language=vi``. Kết luận: hai dạng
truy vấn BỔ SUNG nhau, nên bước 2 phát cả hai thay vì dịch rồi bỏ bản tiếng
Việt (xem ``pipeline/step2_search_retrieval.py``). Đây cũng là lý do prompt
bước 1 yêu cầu sẵn "ít nhất một truy vấn bằng tiếng Anh".
"""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import Optional

from ..models.schemas import Source, SourceLanguage, SourceType
from .base import SearchProvider

_API_URL = "https://api.openalex.org/works"

# Chỉ lấy đúng các trường dùng đến. Bản ghi OpenAlex đầy đủ nặng hàng trăm KB
# (danh sách tác giả, phân loại chủ đề, thống kê trích dẫn theo năm...) và
# ``referenced_works`` của một bài tổng quan có thể tới vài trăm phần tử.
_SELECT = ",".join(
    [
        "id",
        "doi",
        "title",
        "language",
        "type",
        "publication_date",
        "referenced_works",
        "best_oa_location",
        "primary_location",
        "abstract_inverted_index",
    ]
)

_LANG_BY_CODE = {member.value: member for member in SourceLanguage}

# Ký tự chỉ có trong chữ Việt (không có trong tiếng Anh/Pháp/Tây Ban Nha).
_VI_ONLY_CHARS = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯ]|[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]")


def _infer_language(declared: Optional[str], text: str) -> SourceLanguage:
    """Suy ngôn ngữ khi OpenAlex không khai báo.

    Cần thiết vì đo trên kết quả thật (2026-09-16): 1 trong 3 paper trả về
    cho truy vấn tiếng Việt có ``language: null`` dù tiêu đề và tóm tắt hoàn
    toàn tiếng Việt (Tạp chí Khoa học Thương mại). Bỏ qua thì nguồn đó vào
    pipeline với ``OTHER``, và tín hiệu trùng lặp cùng ngôn ngữ / xuyên ngữ
    đều phân loại sai cặp chứa nó — sai ở đầu vào của chính EEC/IR.

    Chỉ suy ra tiếng Việt, KHÔNG suy tiếng Anh: vắng ký tự Việt không có
    nghĩa là tiếng Anh (có thể Pháp, Trung, Nhật...), và đoán sai thành EN sẽ
    tạo cặp "xuyên ngữ" giả.
    """
    known = _LANG_BY_CODE.get(declared or "")
    if known is not None and known is not SourceLanguage.OTHER:
        return known
    if _VI_ONLY_CHARS.search(text):
        return SourceLanguage.VI
    return SourceLanguage.OTHER


def _reconstruct_abstract(inverted: Optional[dict]) -> str:
    """Dựng lại tóm tắt từ ``abstract_inverted_index`` ({từ: [vị trí...]}).

    OpenAlex lưu tóm tắt ở dạng đảo vì lý do bản quyền phân phối. Dựng lại
    theo vị trí cho ra văn bản liền mạch — điều kiện bắt buộc để bước 3 rút
    được câu dẫn nguyên văn và bộ lọc grounding xác minh được câu đó.
    """
    if not inverted:
        return ""
    positions: list[tuple[int, str]] = []
    for word, indices in inverted.items():
        for index in indices or []:
            positions.append((index, word))
    if not positions:
        return ""
    positions.sort()
    return " ".join(word for _, word in positions)


def _parse_date(value: Optional[str]) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value).replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _strip_doi(doi_url: Optional[str]) -> Optional[str]:
    """``https://doi.org/10.1016/x`` -> ``10.1016/x`` (dạng đối chiếu được).

    Cần chuẩn hoá vì ``referenced_works`` dùng OpenAlex id còn nguồn khác
    (Crossref, trích dẫn trong bài báo) dùng DOI trần; giữ cả hai dạng trong
    ``external_ids`` để cạnh trích dẫn khớp được bất kể phía nào khai báo.
    """
    if not doi_url:
        return None
    return doi_url.removeprefix("https://doi.org/").removeprefix("http://doi.org/")


class OpenAlexSearchProvider(SearchProvider):
    """Tìm công bố khoa học; trả tóm tắt làm ``raw_text``.

    KHÔNG tải PDF ở đây: provider chỉ truy vấn siêu dữ liệu (một lượt gọi API
    cho mỗi truy vấn), còn việc nâng cấp lên toàn văn là một lượt fetch tốn
    thời gian và có thể thất bại (403 từ nhà xuất bản, PDF ảnh scan) nên do
    bước 2 quyết định theo ngân sách — xem ``fulltext_url``.
    """

    def __init__(
        self,
        *,
        mailto: str = "",
        api_key: Optional[str] = None,
        timeout_seconds: int = 20,
        only_open_access: bool = False,
    ) -> None:
        self.mailto = mailto
        # Khoá đọc từ môi trường, không đưa vào file cấu hình: cấu hình được
        # commit vào repo luận văn còn khoá thì không được.
        self.api_key = api_key if api_key is not None else os.environ.get("OPENALEX_API_KEY", "")
        self.timeout_seconds = timeout_seconds
        self.only_open_access = only_open_access

    def _request(self, params: dict) -> dict:
        query = dict(params)
        if self.api_key:
            query["api_key"] = self.api_key
        elif self.mailto:
            # Không có khoá thì OpenAlex vẫn phục vụ "polite pool" khi khai
            # báo email liên hệ; thiếu cả hai sẽ bị giới hạn tốc độ.
            query["mailto"] = self.mailto
        url = f"{_API_URL}?{urllib.parse.urlencode(query)}"
        with urllib.request.urlopen(url, timeout=self.timeout_seconds) as response:
            return json.load(response)

    def search(
        self,
        query: str,
        max_results: int = 8,
        *,
        include_domains: Optional[list[str]] = None,
    ) -> list[Source]:
        """``include_domains`` bị bỏ qua: OpenAlex lập chỉ mục theo tạp chí,
        không theo domain web (xem hợp đồng của ``SearchProvider.search``).

        Lỗi mạng/API trả list rỗng thay vì raise, đúng hợp đồng interface: mất
        nhánh học thuật thì lần chạy vẫn còn nguồn báo, và số nguồn thu được
        đã hiện trong số đo tiến độ của bước 2 để người dùng thấy nhánh này
        không trả về gì.
        """
        params = {
            "search": query,
            "per-page": str(max(1, min(int(max_results), 50))),
            "select": _SELECT,
        }
        if self.only_open_access:
            params["filter"] = "is_oa:true"
        try:
            payload = self._request(params)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError, ValueError):
            return []
        return [
            source
            for source in (self._to_source(work) for work in payload.get("results") or [])
            if source is not None
        ]

    def _to_source(self, work: dict) -> Optional[Source]:
        best_oa = work.get("best_oa_location") or {}
        primary = work.get("primary_location") or {}
        doi = _strip_doi(work.get("doi"))
        work_id = work.get("id") or ""

        landing = (
            best_oa.get("landing_page_url")
            or primary.get("landing_page_url")
            or work.get("doi")
            or work_id
        )
        if not landing:
            return None

        # Định danh của chính bài này, giữ mọi dạng có thể bị bài khác dẫn:
        # OpenAlex id (dạng referenced_works dùng), DOI có và không có prefix.
        external_ids = [i for i in (work_id, work.get("doi"), doi) if i]

        venue = ((primary.get("source") or {}) or (best_oa.get("source") or {})).get(
            "display_name"
        ) or ""

        title = work.get("title") or ""
        abstract = _reconstruct_abstract(work.get("abstract_inverted_index"))

        return Source(
            url=landing,
            title=title,
            raw_text=abstract,
            language=_infer_language(work.get("language"), f"{title} {abstract}"),
            retrieved_via="connector:openalex",
            published_at=_parse_date(work.get("publication_date")),
            source_type=SourceType.SCHOLARLY,
            venue=venue,
            doi=doi,
            fulltext_url=best_oa.get("pdf_url") or primary.get("pdf_url"),
            external_ids=external_ids,
            referenced_ids=list(work.get("referenced_works") or []),
        )
