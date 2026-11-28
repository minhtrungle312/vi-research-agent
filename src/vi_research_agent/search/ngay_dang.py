"""Ngày đăng của nguồn — chỉ lấy ngày mà NGUỒN TỰ KHAI, không đoán.

Vì sao cần (đánh giá ghi50, 10/11/2026): chỉ 658/7.071 nguồn (9%) có
``published_at``. Bộ phát hiện bất đồng vì thế không biết bên nào mới hơn, và
khoảng 1/3 số cặp bị gọi là "mâu thuẫn" thực ra là thông tin đã được CẬP NHẬT
(dự báo IMF cũ vs mới, dự kiến vs chính thức).

Thứ tự, từ chắc đến kém chắc (đo trên 7.071 nguồn của ghi50):

1. ``api`` — trường ngày do API tìm kiếm trả về (658).
2. ``url`` — ngày nằm trong đường dẫn: ``/2026/05/22/`` hoặc hậu tố 14 chữ
   số kiểu ``-20261022153045.htm`` (73).
3. ``doan_trich`` — tiền tố ngày của đoạn trích công cụ tìm kiếm:
   ``"Nov 17, 2025 — …"`` (1.101).
4. ``nhan_trang`` — nhãn tường minh trong 1.500 ký tự đầu: "Ngày đăng:",
   "Cập nhật:", "Published", "Posted on" + dd/mm/yyyy.

CỐ Ý KHÔNG dùng: ngày kiểu "Thứ Bảy, 31/10/2026" ở đầu trang — trên
vneconomy.vn đó là ngày HÔM NAY trên banner, không phải ngày đăng bài; ngày
bất kỳ trong thân bài — thường là ngày của SỰ KIỆN ("Ngày 04/5/2025, Quốc hội
ban hành…").

Ngày sau ``retrieved_at`` quá một ngày bị loại (không thể đăng sau khi lấy).
"""
from __future__ import annotations

import datetime as dt
import re
from typing import Optional

_THANG_EN = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}

_R_URL_NGAY = re.compile(r"/((?:19|20)\d{2})/(\d{1,2})/(\d{1,2})/")
_R_URL_14 = re.compile(r"-(20\d{2})(\d{2})(\d{2})\d{6}\.(?:htm|html)\b")
_R_TIEN_TO_EN = re.compile(
    r"^\s*(?:Updated\s+|Published\s+)?([A-Z][a-z]{2})[a-z]*\.?\s+(\d{1,2}),\s+((?:19|20)\d{2})\s*[—–-]"
)
_R_NHAN = re.compile(
    r"(?:Ngày\s+đăng|Đăng\s+ngày|Ngày\s+cập\s+nhật|Cập\s+nhật|Xuất\s+bản|Published|Posted\s+on)"
    r"\s*:?\s*(?:lúc\s*)?(?:\d{1,2}:\d{2}\s*)?(?:,\s*)?(\d{1,2})[/-](\d{1,2})[/-]((?:19|20)\d{2})",
    re.I,
)


def _ngay(y, m, d) -> Optional[dt.date]:
    try:
        return dt.date(int(y), int(m), int(d))
    except (TypeError, ValueError):
        return None


def doc_ngay_api(gia_tri) -> Optional[dt.datetime]:
    """Ngày dạng chuỗi do API trả (ISO hoặc RFC 2822)."""
    if not gia_tri:
        return None
    s = str(gia_tri).strip()
    try:
        t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        return t
    except ValueError:
        pass
    try:
        from email.utils import parsedate_to_datetime

        return parsedate_to_datetime(s)
    except (TypeError, ValueError, IndexError):
        return None


def doan_ngay_dang(url: str, van_ban: str) -> tuple[Optional[dt.date], Optional[str]]:
    """(ngày, cách lấy) hoặc (None, None)."""
    u = url or ""
    m = _R_URL_NGAY.search(u) or _R_URL_14.search(u)
    if m and (d := _ngay(*m.groups())):
        return d, "url"
    t = van_ban or ""
    m = _R_TIEN_TO_EN.match(t)
    if m and m[1].lower() in _THANG_EN and (d := _ngay(m[3], _THANG_EN[m[1].lower()], m[2])):
        return d, "doan_trich"
    m = _R_NHAN.search(t[:1500])
    if m and (d := _ngay(m[3], m[2], m[1])):
        return d, "nhan_trang"
    return None, None


def gan_ngay_dang(sources: list) -> int:
    """Điền ``published_at`` (+ ``published_at_nguon``) cho nguồn chưa có.
    Trả số nguồn được điền. Không ghi đè ngày đã có."""
    n = 0
    for s in sources:
        if getattr(s, "published_at", None):
            if not getattr(s, "published_at_nguon", None):
                s.published_at_nguon = "api"
            continue
        d, cach = doan_ngay_dang(s.url, s.raw_text)
        if d is None:
            continue
        lay = getattr(s, "retrieved_at", None)
        if lay is not None and d > (lay.date() + dt.timedelta(days=1)):
            continue
        s.published_at = dt.datetime(d.year, d.month, d.day)
        s.published_at_nguon = cach
        n += 1
    return n
