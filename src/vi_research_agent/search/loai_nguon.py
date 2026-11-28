"""Nhận diện nguồn MẠNG XÃ HỘI và quyết định có dùng làm bằng chứng hay không.

Vì sao cần (đợt ghi50, 50 câu, 10/11/2026):

* facebook.com là domain được dẫn NHIỀU NHẤT (224 lượt, hơn cả thuvienphapluat
  và vnexpress); youtube.com 81, linkedin.com 44; 16,6% câu báo cáo dẫn ít
  nhất một nguồn mạng xã hội;
* "nguồn" mạng xã hội gần như luôn chỉ là ĐOẠN TRÍCH của công cụ tìm kiếm
  (415 nguồn có bằng chứng, trung vị 145 ký tự, nhiều đoạn kết bằng
  "…Read more") — không có toàn văn để kiểm ngữ cảnh;
* 27% nhận định có ≥ 2 nguồn dựa một phần vào mạng xã hội, tức EEC đang đếm
  một bài đăng lại trên fanpage như một xác nhận độc lập.

Quyết định của người làm luận văn (10/11/2026): nguồn mạng xã hội KHÔNG phải
nguồn uy tín — hoặc đánh dấu là không uy tín, hoặc không tham khảo. Hai chế
độ (``search.nguon_mxh``):

* ``loai_bo`` (mặc định) — không đọc, không bóc tách: không bao giờ thành
  bằng chứng hay trích dẫn. Hạn mức đọc dành cho nguồn khác.
* ``danh_dau`` — vẫn đọc, nhưng hồ sơ nguồn ghi "mạng xã hội — không phải
  nguồn uy tín" và bằng chứng từ nguồn đó KHÔNG tính vào EEC/IR.
* ``giu_nguyen`` — hành vi trước 10/11/2026, để so sánh/ablation.
"""
from __future__ import annotations

from typing import Iterable, Optional
from urllib.parse import urlparse

MIEN_MXH_MAC_DINH: tuple[str, ...] = (
    "facebook.com", "fb.com", "fb.watch",
    "youtube.com", "youtu.be",
    "tiktok.com",
    "linkedin.com",
    "x.com", "twitter.com",
    "instagram.com", "threads.net",
    "reddit.com", "quora.com", "pinterest.com",
    "zalo.me", "t.me",
)

KHOA_MXH = "mang_xa_hoi"
NHAN_MXH = "mạng xã hội — không phải nguồn uy tín"


def mien_cua(url_hoac_mien: Optional[str]) -> str:
    s = (url_hoac_mien or "").strip().lower()
    if "://" in s:
        s = urlparse(s).netloc
    s = s.split("@")[-1].split(":")[0]
    return s.removeprefix("www.")


def _khop(mien: str, muc: str) -> bool:
    """Hậu tố ở RANH GIỚI nhãn: m.facebook.com khớp facebook.com,
    notfacebook.com thì không."""
    m = muc.lower().lstrip(".")
    return bool(mien) and bool(m) and (mien == m or mien.endswith("." + m))


def la_mang_xa_hoi(url_hoac_mien: Optional[str], danh_sach: Optional[Iterable[str]] = None) -> bool:
    mien = mien_cua(url_hoac_mien)
    return any(_khop(mien, m) for m in (danh_sach if danh_sach is not None else MIEN_MXH_MAC_DINH))


def tach_nguon_mxh(sources: list, danh_sach: Optional[Iterable[str]] = None) -> tuple[list, list]:
    """(nguồn giữ lại, nguồn mạng xã hội) — giữ nguyên thứ tự."""
    ds = tuple(danh_sach) if danh_sach is not None else MIEN_MXH_MAC_DINH
    giu, mxh = [], []
    for s in sources:
        (mxh if la_mang_xa_hoi(getattr(s, "url", None) or getattr(s, "domain", None), ds) else giu).append(s)
    return giu, mxh
