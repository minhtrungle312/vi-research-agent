"""Tiền xử lý tiếng Việt: tách từ và chuẩn hoá dấu.

Theo Bảng 1 (proposal, trục 'Tiền xử lý'): "Tiếng Việt có đặc điểm từ gồm
nhiều âm tiết, nên cần tách từ phù hợp để việc so sánh và phát hiện trùng
lặp chính xác hơn". Module này là bước bắt buộc trước khi lập chỉ mục hoặc
tạo vector nhúng (dùng ở bước 3 'Bóc tách thông tin' và bước 4 'Gộp bằng
chứng').
"""
from __future__ import annotations

import unicodedata

# Tiếng Việt có hai cách đặt dấu thanh phổ biến trên một số nguyên âm đôi
# (vd: "hòa" đặt dấu trên "o" và "hoà" đặt dấu trên "a" cho cùng một từ).
# Văn bản trên mạng trộn lẫn cả hai cách viết, gây sai lệch khi so sánh
# trùng lặp nếu không quy về một dạng thống nhất. Bảng dưới đây quy về vế
# phải làm dạng chính tắc (lựa chọn tuỳ ý, quan trọng là áp dụng nhất quán).
# Đây là danh sách hạt giống — mở rộng dần khi gặp thêm trường hợp qua dữ
# liệu thực nghiệm (mục 5.4 proposal, thí nghiệm cắt bỏ).
_TONE_STYLE_VARIANTS = {
    "òa": "oà", "óa": "oá", "ỏa": "oả", "õa": "oã", "ọa": "oạ",
    "òe": "oè", "óe": "oé", "ỏe": "oẻ", "õe": "oẽ", "ọe": "oẹ",
    "ùy": "uỳ", "úy": "uý", "ủy": "uỷ", "ũy": "uỹ", "ụy": "uỵ",
}


def normalize_diacritics(text: str) -> str:
    """Chuẩn hoá Unicode (NFC) và kiểu đặt dấu thanh trước khi so sánh/index.

    NFC quan trọng hơn cả: cùng một chữ có dấu có thể được mã hoá dựng sẵn
    (NFC) hoặc tổ hợp base + dấu rời (NFD) tuỳ nguồn/hệ điều hành sinh ra văn
    bản — nếu không chuẩn hoá, hai chuỗi "giống hệt" khi hiển thị sẽ khác
    nhau ở mức byte, làm hỏng mọi so sánh trùng lặp ở bước gộp bằng chứng.
    """
    normalized = unicodedata.normalize("NFC", text)
    for variant, canonical in _TONE_STYLE_VARIANTS.items():
        normalized = normalized.replace(variant, canonical)
        normalized = normalized.replace(variant.upper(), canonical.upper())
    return normalized


def segment_words(text: str, segmenter: str = "underthesea") -> list[str]:
    """Tách từ tiếng Việt (từ có thể gồm nhiều âm tiết, vd 'nghiên_cứu').

    Mặc định dùng ``underthesea`` (thuần Python, dễ cài). ``vncorenlp`` cần
    Java runtime nên để làm lựa chọn thay thế qua cấu hình
    (``preprocessing.word_segmenter`` trong config/default.yaml).
    """
    normalized = normalize_diacritics(text)
    if segmenter == "underthesea":
        try:
            from underthesea import word_tokenize
        except ImportError as exc:  # pragma: no cover
            raise ImportError(
                "Cần cài `underthesea`: pip install underthesea"
            ) from exc
        return word_tokenize(normalized)
    if segmenter == "vncorenlp":
        raise NotImplementedError(
            "Cài đặt VnCoreNLP cần khởi tạo JVM riêng (py4j) — xem "
            "https://github.com/vncorenlp/VnCoreNLP. Chưa cắm trong scaffold "
            "này; dùng 'underthesea' hoặc tự bổ sung wrapper tại đây."
        )
    raise ValueError(f"Word segmenter không hỗ trợ: {segmenter!r}")
