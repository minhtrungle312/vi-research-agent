"""Nhận diện ngôn ngữ của MỘT đoạn văn bản (vi / en / other).

Vì sao cần (đo trên các lần chạy 17/10/2026): ngôn ngữ trước đây gán cho cả
trang, đoán bằng "có ký tự Việt nào không" trên toàn bộ nội dung trang. Trang
tiếng Anh có một chữ Việt ở menu/chân trang bị gán ``vi``; trang tiếng Anh
không có chữ Việt nào bị gán ``other`` — và ``other`` bị loại khỏi CẢ hai tín
hiệu tương đồng (cùng ngôn ngữ và xuyên ngữ). Ngưỡng tương đồng được chọn theo
cặp ngôn ngữ (Bảng 1, trục "Gộp bằng chứng"), nên nhãn sai nghĩa là áp sai
ngưỡng, hoặc bỏ qua hẳn cặp đó.

Ngôn ngữ cần cho việc so tương đồng là ngôn ngữ của ĐOẠN TRÍCH, không phải của
trang: một trang tiếng Việt có thể trích nguyên văn một câu tiếng Anh.

Cách nhận diện cố ý đơn giản, tất định, không phụ thuộc thư viện ngoài:

* **vi** — tỷ lệ chữ cái mang dấu riêng của tiếng Việt (ă â đ ê ô ơ ư và các
  nguyên âm mang dấu thanh) đạt ngưỡng. Dùng tỷ lệ thay vì "có ít nhất một ký
  tự" để một tên riêng có dấu trong câu tiếng Anh không lật nhãn.
* **en** — chữ Latin không dấu chiếm ưu thế VÀ đủ từ chức năng tiếng Anh. Điều
  kiện từ chức năng ngăn đoạn tiếng Việt viết không dấu, tiếng Pháp/Đức hay một
  chuỗi mã số bị gán nhầm ``en`` — gán nhầm ``en`` tạo cặp "xuyên ngữ" giả.
* còn lại — **other**.
"""
from __future__ import annotations

import re
import unicodedata

from ..models.schemas import SourceLanguage

# Chữ cái chỉ tiếng Việt dùng (sau NFC), không tính chữ hoa vì đã lower().
_CHU_VIET = set(
    "ăâđêôơư"
    "àằầèềìòồờùừỳ"
    "áắấéếíóốớúứý"
    "ảẳẩẻểỉỏổởủửỷ"
    "ãẵẫẽễĩõỗỡũữỹ"
    "ạặậẹệịọộợụựỵ"
)
_TU_CHUC_NANG_EN = frozenset(
    """the of and to in is are was were be been for on with by as at from that
    this these those it its an or not which has have had will would can could
    than more into their they he she we our between under over per such also
    but if about after before during while because said says""".split()
)
_TU = re.compile(r"[^\W\d_]+", re.UNICODE)

# Ngưỡng — chọn bảo thủ, kiểm trên trích dẫn thật (tests/test_ngon_ngu.py).
TY_LE_CHU_VIET_TOI_THIEU = 0.08
"""Tiếng Việt thật có ~25–40% chữ cái mang dấu; câu Anh chứa một tên riêng
Việt ("Hoà Phát") dưới 5%."""
TY_LE_TU_CHUC_NANG_EN_TOI_THIEU = 0.12
"""Văn xuôi tiếng Anh: ~35–50% số từ là từ chức năng."""
SO_TU_TOI_THIEU = 3


def nhan_dien_ngon_ngu(van_ban: str) -> SourceLanguage:
    van_ban = unicodedata.normalize("NFC", van_ban or "").lower()
    chu = [c for c in van_ban if c.isalpha()]
    if not chu:
        return SourceLanguage.OTHER
    so_chu_viet = sum(c in _CHU_VIET for c in chu)
    if so_chu_viet / len(chu) >= TY_LE_CHU_VIET_TOI_THIEU:
        return SourceLanguage.VI
    tu = _TU.findall(van_ban)
    if len(tu) < SO_TU_TOI_THIEU:
        return SourceLanguage.OTHER
    latin = sum(c.isascii() for c in chu) / len(chu)
    chuc_nang = sum(t in _TU_CHUC_NANG_EN for t in tu) / len(tu)
    # 0.85 chứ không 0.95: câu Anh có tên riêng Việt ("Hoà Phát") vẫn là câu Anh;
    # tiếng Pháp/Đức có dấu đã bị chặn bởi điều kiện từ chức năng.
    if latin >= 0.85 and chuc_nang >= TY_LE_TU_CHUC_NANG_EN_TOI_THIEU:
        return SourceLanguage.EN
    return SourceLanguage.OTHER


def ngon_ngu_trich_dan(quote: str, ngon_ngu_nguon: SourceLanguage) -> SourceLanguage:
    """Ngôn ngữ của một đoạn trích; không nhận diện được thì lấy nhãn của nguồn.

    Lùi về nhãn nguồn chỉ khi đoạn trích quá ngắn / toàn số (``other``): khi đó
    văn bản không đủ để quyết định, còn nhãn trang ít nhất là một phỏng đoán.
    """
    lang = nhan_dien_ngon_ngu(quote)
    return ngon_ngu_nguon if lang is SourceLanguage.OTHER else lang


def ngon_ngu_bang_chung(ev, nguon) -> SourceLanguage:
    """Ngôn ngữ dùng cho so tương đồng: của đoạn trích nếu có, không thì của
    nguồn (run trước 07/11/2026 chưa có ``ExtractedEvidence.language``)."""
    return ev.language or (nguon.language if nguon is not None else SourceLanguage.OTHER)
