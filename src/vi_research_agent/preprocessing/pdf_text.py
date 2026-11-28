"""Bóc tách văn bản từ PDF.

Vì sao cần: nguồn học thuật truy cập mở gần như luôn là PDF, và bộ fetch HTML
(``search/browser_provider.py``) trước đây parse ``response.text`` của một PDF
thành rỗng — nguồn lọt qua bước 2 với ``raw_text=""`` rồi bị bộ lọc grounding
ở bước 3 loại sạch, nên một paper đúng chủ đề biến mất không để lại dấu vết.

Dùng ``pypdfium2`` (không phải PyMuPDF) vì giấy phép Apache-2.0/BSD phù hợp
với repo luận văn; PyMuPDF là AGPL.

Giới hạn đã biết, cần ghi rõ khi báo cáo số liệu Chương 4:
  - PDF scan ảnh không có lớp text sẽ ra rỗng (cần OCR — ngoài phạm vi).
  - PDF hai cột có thể bị trộn dòng giữa hai cột. Điều này KHÔNG làm sai
    chỉ số EEC/IR (vốn tính trên độ tương đồng nhúng và khoá nguồn gốc) nhưng
    có thể làm bộ lọc grounding từ chối một câu dẫn đúng, vì câu trong PDF
    gốc bị chèn chữ từ cột bên cạnh.
"""
from __future__ import annotations

import re

_MAX_PAGES_DEFAULT = 30
"""Trần số trang mặc định. Một paper thường 8-30 trang; báo cáo tổ chức quốc
tế có thể 300 trang mà phần liên quan chỉ ở đầu — đọc hết vừa chậm vừa làm
loãng văn bản đưa cho LLM ở bước 3."""

_WS = re.compile(r"[ \t\u00a0]+")
_MULTI_NEWLINE = re.compile(r"\n{3,}")


def extract_pdf_text(data: bytes, *, max_pages: int = _MAX_PAGES_DEFAULT) -> str:
    """Trả về văn bản của ``data`` (nội dung PDF), hoặc "" nếu không đọc được.

    Không raise khi PDF hỏng/không có lớp text: nguồn không đọc được phải đi
    tiếp như một nguồn thiếu toàn văn (đã có ``so_nguon_thieu_toan_van`` ở số
    đo bước 2 đếm đúng ca này) chứ không được làm vỡ cả lần chạy.
    """
    try:
        import pypdfium2 as pdfium
    except ImportError as exc:  # pragma: no cover - phụ thuộc khai báo ở requirements
        raise ImportError(
            "Cần cài `pypdfium2` để đọc nguồn PDF: pip install pypdfium2"
        ) from exc

    if not is_pdf_bytes(data):
        return ""

    try:
        document = pdfium.PdfDocument(data)
    except Exception:  # pypdfium2 raise PdfiumError cho PDF hỏng
        return ""

    parts: list[str] = []
    try:
        for index in range(min(len(document), max_pages)):
            try:
                page_text = document[index].get_textpage().get_text_range()
            except Exception:
                continue  # một trang hỏng không nên bỏ cả tài liệu
            if page_text:
                parts.append(page_text)
    finally:
        try:
            document.close()
        except Exception:
            pass

    return _normalize("\n".join(parts))


def is_pdf_bytes(data: bytes) -> bool:
    """Nhận PDF theo chữ ký đầu tệp, không tin ``Content-Type``.

    Nhiều cổng thông tin trong nước trả ``text/html`` cho file PDF (và ngược
    lại, trả ``application/octet-stream`` cho HTML), nên header không đủ để
    quyết định — xem ``search/browser_provider.py``.
    """
    return data[:5] == b"%PDF-"


def _normalize(text: str) -> str:
    """Gộp khoảng trắng và bỏ dấu gạch nối cuối dòng do ngắt dòng.

    Ngắt dòng giữa từ ("xuất kh-\\nẩu") làm câu dẫn không khớp nguyên văn với
    bất kỳ chuỗi nào bước 3 rút ra, nên phải nối lại trước khi lưu.
    """
    # pdfium đánh dấu chỗ GẠCH NỐI bị bỏ khi ngắt dòng bằng U+FFFE
    # (noncharacter), khác với ngắt dòng thường mà nó trả về "\r\n" — đo trực
    # tiếp trên ba ca fixture (2026-09-16): ["car-", "bon"] cho
    # 'car\ufffebon', còn ["abc", "def"] cho 'abc\r\ndef'. Nhờ phân biệt được
    # nên nối liền U+FFFE là đúng ("carbon"), không phải thay bằng "\n".
    #
    # Lọt ký tự này thì nó nằm giữa một từ của mọi PDF có gạch nối cuối dòng:
    # bước 3 rút ra quote chứa U+FFFE, bộ lọc grounding vẫn báo khớp (vì so
    # với cùng raw_text đó), nhưng quote vào báo cáo là chuỗi người đọc không
    # tìm lại được trong bản gốc.
    text = text.replace("\ufffe", "").replace("\ufeff", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    text = _WS.sub(" ", text)
    text = "\n".join(line.strip() for line in text.split("\n"))
    return _MULTI_NEWLINE.sub("\n\n", text).strip()
