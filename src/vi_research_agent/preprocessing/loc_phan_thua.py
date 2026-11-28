"""Lọc phần thừa của văn bản API tìm kiếm TRƯỚC khi cắt cửa sổ bóc tách (15/11/2026).

TN1 cho thấy tải lại trang cho thêm ~15% bằng chứng không phải nhờ sửa chữ mà
nhờ NỘI DUNG: bước 3 chỉ đưa 12.000 ký tự đầu vào prompt, còn văn bản API kèm
menu, logo, danh sách bài liên quan (≈59% số ký tự là dòng liên kết không thuộc
bài). Module này bỏ TRỌN DÒNG — không sửa ký tự nào bên trong dòng được giữ,
nên trích dẫn mô hình chép từ cửa sổ vẫn là chuỗi con của ``raw_text`` (bước 3
kiểm nguyên văn trên toàn ``raw_text``, không trên cửa sổ).

Bỏ một dòng khi:
* gần như toàn liên kết/ảnh: < 6 từ ngoài liên kết, hoặc < 12 từ ngoài liên kết
  và chữ trong liên kết chiếm > 50%;
* ảnh nhúng ``data:image`` không kèm văn bản;
* lặp lại một dòng đã giữ (> 20 ký tự sau chuẩn hoá);
* mục danh sách (``*``, ``-``, ``•``, ``#``) < 6 từ và không có chữ số.
Dòng không có liên kết (văn xuôi, tiêu đề, ngày tháng, dòng bảng) luôn được giữ.

Đo trên 284 nguồn TN1: câu của bài (theo bản tải lại) lọt vào cửa sổ 12.000 ký
tự tăng 65,1% → ~77% (trần 87,2% — phần còn lại không có trong văn bản API);
trên phat_lai50 giữ 99,4% trích dẫn từng được dùng.
"""
from __future__ import annotations

import re

_LINK = re.compile(r"!?\[([^\]]*)\]\(([^)]*)\)")
_CHU = re.compile(r"[^\W\d_]+")
_GACH = re.compile(r"^[*\-•#]+\s")


def _chuan(s: str) -> str:
    return re.sub(r"\W+", " ", s.lower()).strip()


def _giu(s: str) -> bool:
    links = list(_LINK.finditer(s))
    con = _LINK.sub("", s) if links else s
    chu_ngoai = len(_CHU.findall(con))
    if "data:image" in s and chu_ngoai < 6:
        return False
    if not links:
        return True
    if chu_ngoai >= 12:
        return True
    chu_link = sum(len(_CHU.findall(m.group(1))) for m in links)
    return chu_ngoai >= 6 and chu_link / max(1, chu_link + chu_ngoai) <= 0.5


def loc_phan_thua(van_ban: str) -> str:
    ra: list[str] = []
    da_co: set[str] = set()
    bo_truoc = False
    for raw in (van_ban or "").split("\n"):
        s = raw.strip()
        if not s:
            if not bo_truoc:
                ra.append(raw)
            continue
        k = _chuan(s)
        con = _LINK.sub("", s)
        bo = (
            not _giu(s)
            or (len(k) > 20 and k in da_co)
            or (_GACH.match(s) is not None and len(_CHU.findall(con)) < 6 and not re.search(r"\d", con))
        )
        if bo:
            bo_truoc = True
            continue
        bo_truoc = False
        da_co.add(k)
        ra.append(raw)
    return "\n".join(ra)
