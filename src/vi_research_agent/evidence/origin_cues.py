"""Trích "khoá nguồn gốc" từ văn bản tiếng Việt — cơ sở cho tín hiệu
``common_source`` (mục 5.4 proposal, tín hiệu thứ năm).

Vì sao cần module riêng
-----------------------
Bốn tín hiệu phụ thuộc ban đầu đều so sánh TRỰC TIẾP hai bằng chứng với nhau
(cosine embedding, trùng câu, quote chứa quote). Chúng không thể bắt được
dạng phụ thuộc mà hai bài **viết độc lập, câu chữ khác hẳn nhau** nhưng cùng
dẫn lại **một tài liệu gốc thứ ba không nằm trong tập bằng chứng** — ví dụ
hai bài cùng đưa số GDP 8,18% từ một công bố của Cục Thống kê. Tài liệu gốc
thường không được retrieve về, nên không có đỉnh nào trong đồ thị để nối
cạnh tới: phụ thuộc tồn tại qua một đỉnh vô hình.

Cách giải quyết ở đây là **không** cố dựng đỉnh vô hình đó, mà rút ra một
*khoá* định danh nguồn gốc từ chính văn bản hai bên. Hai bằng chứng chia sẻ
khoá thì coi như cùng nguồn gốc. Đây là quan hệ **phân lớp tương đương**
(mọi bài cùng khoá tạo thành một lớp), khác về bản chất với bốn tín hiệu
từng-cặp — và khớp trực tiếp với cách ``metrics.cluster_design_effect`` áp
design effect theo từng cụm liên thông.

Ba loại khoá, xếp theo độ đặc trưng giảm dần
--------------------------------------------
1. ``vb:``  — số hiệu văn bản pháp luật (``Công văn 412/TTg-TCCV``,
   ``Nghị định 12/2026/NĐ-CP``). Đặc trưng gần như tuyệt đối: định dạng số
   hiệu văn bản Việt Nam hầu như không trùng ngẫu nhiên.
2. ``so:``  — trị số đặc thù (``8,18%``, ``85.000 tỷ``, ``409 người``). Chỉ
   nhận số **đủ hiếm** (xem ``_is_distinctive_number``): ``50%`` hay ``100%``
   bị loại vì quá phổ biến.
3. ``cq:``  — cơ quan phát ngôn **kèm** mốc thời gian
   (``Cục Thống kê`` + ``3/7/2026``). Bắt buộc có cả hai: chỉ riêng tên cơ
   quan thì quá lỏng (rất nhiều bài nhắc "Bộ Tài chính" mà không liên quan
   nguồn gốc nhau).

Giới hạn đã biết
----------------
* Trường hợp chỉ chia sẻ **cơ quan mà khác mốc thời gian** (ví dụ hai bản tin
  thời tiết cùng lấy từ Trung tâm Dự báo KTTV Quốc gia nhưng khác ngày) sẽ
  KHÔNG sinh khoá — đây là lựa chọn có ý thức, đổi độ nhạy lấy độ chính xác.
* So khớp có phân biệt dấu tiếng Việt; văn bản viết không dấu sẽ không khớp.
"""
from __future__ import annotations

import re
import unicodedata

# Các loại văn bản hành chính/pháp luật thường được báo chí dẫn lại. Danh
# sách mở — thêm loại mới chỉ cần bổ sung vào đây.
_DOC_TYPES = (
    r"(?:công\s+văn|nghị\s+định|quyết\s+định|thông\s+tư|nghị\s+quyết|chỉ\s+thị"
    r"|công\s+điện|kết\s+luận|thông\s+báo|công\s+hàm|công\s+thư|luật|pháp\s+lệnh)"
)
# Bắt buộc có từ chỉ loại văn bản đứng trước số hiệu: nếu bắt số hiệu "trần"
# thì các mốc ngày dạng 5/4 cũng khớp, gây nối cạnh sai hàng loạt.
_DOC_NUMBER_RE = re.compile(
    _DOC_TYPES + r"\s+(?:số\s+)?(\d{1,6}(?:\s*/\s*[A-Za-zĐđ0-9\-\.]+){1,3})",
    re.IGNORECASE,
)

# Phần trăm, nhận cả "%" và chữ "percent" của bài tiếng Anh. Khoá được
# chuẩn hoá về dấu phẩy thập phân kiểu Việt, nên "8.18 percent" (Xinhua) và
# "8,18%" (Tuổi Trẻ) cho CÙNG một khoá — đúng loại phụ thuộc xuyên ngôn ngữ
# mà detector dịch-tương-đương không bắt được (hai bài không dịch của nhau).
_PERCENT_RE = re.compile(r"(\d{1,3}(?:[.,]\d+)?)\s*(?:%|per\s?cent\b)")
# Số lớn viết theo lối Việt Nam (dấu chấm phân nhóm nghìn): 85.000, 1.234.567
_GROUPED_NUMBER_RE = re.compile(r"\b\d{1,3}(?:\.\d{3})+\b")
# Số nguyên kèm đơn vị đo — "409 người", "85.000 tỷ". Có đơn vị mới coi là
# trị số thống kê; số trần dễ là số trang, mã, năm.
_INT_WITH_UNIT_RE = re.compile(
    r"\b(\d[\d.]*)\s*(người|ca|vụ|tỷ|tỉ|triệu|nghìn|ngàn|đồng|usd|tấn|km|ha|m2|mw|kwh)\b",
    re.IGNORECASE,
)
# Số lớn viết theo lối Anh (dấu phẩy phân nhóm nghìn): 85,000 — cùng trị số
# với "85.000" tiếng Việt nên phải đưa về cùng khoá.
_EN_GROUPED_NUMBER_RE = re.compile(r"\b\d{1,3}(?:,\d{3})+\b")
# Thập phân kiểu Việt. Giới hạn 1-2 chữ số sau dấu phẩy để không nhầm với
# dấu phân nhóm nghìn kiểu Anh ở trên (``85,000`` không khớp vì ``\b`` chặn).
# Đánh đổi đã biết: số thập phân Việt có 3 chữ số lẻ (``8,185``) sẽ bị đọc
# thành 8185 kiểu Anh — hiếm trong văn bản báo chí.
_DECIMAL_RE = re.compile(r"\b\d+,\d{1,2}\b")

_DATE_FULL_RE = re.compile(r"\b(\d{1,2})[/\-](\d{1,2})[/\-](\d{4})\b")
# Dạng ngày/tháng phải có chữ "ngày" dẫn trước, vì "5/4" trần trùng định dạng
# với phân số và một phần số hiệu văn bản.
_DATE_DAY_MONTH_RE = re.compile(r"ngày\s+(\d{1,2})[/\-](\d{1,2})\b(?![/\-]\d)")

# Cơ quan/tổ chức hay là NGUỒN GỐC của số liệu và chỉ đạo trong tin tiếng
# Việt, dạng {tên chuẩn: các biến thể cách gọi}.
#
# Vì sao phải gom biến thể về tên chuẩn: hai bài cùng dẫn một nguồn thường
# gọi tên nguồn khác nhau ("Thủ tướng" vs "Thủ tướng Chính phủ", "Cục Thống
# kê" vs "Tổng cục Thống kê"). Nếu lấy nguyên chuỗi khớp làm khoá thì hai
# cách gọi sinh hai khoá khác nhau và tín hiệu trượt đúng lúc cần nó nhất.
#
# Danh sách mở; thêm cơ quan mới chỉ cần thêm một dòng.
_ORG_ALIASES: dict[str, tuple[str, ...]] = {
    "thủ tướng": ("thủ tướng chính phủ", "thủ tướng"),
    "phó thủ tướng": ("phó thủ tướng chính phủ", "phó thủ tướng"),
    "cục thống kê": ("tổng cục thống kê", "cục thống kê"),
    "văn phòng chính phủ": ("văn phòng chính phủ", "vpcp"),
    "chính phủ": ("chính phủ",),
    "quốc hội": ("quốc hội",),
    "ủy ban thường vụ quốc hội": (
        "ủy ban thường vụ quốc hội",
        "uỷ ban thường vụ quốc hội",
    ),
    "bộ tài chính": ("bộ tài chính",),
    "bộ y tế": ("bộ y tế",),
    "bộ công thương": ("bộ công thương",),
    "bộ nội vụ": ("bộ nội vụ",),
    "bộ ngoại giao": ("bộ ngoại giao",),
    "bộ xây dựng": ("bộ xây dựng",),
    "bộ giáo dục và đào tạo": ("bộ giáo dục và đào tạo",),
    "bộ khoa học và công nghệ": ("bộ khoa học và công nghệ",),
    "bộ nông nghiệp": ("bộ nông nghiệp và phát triển nông thôn", "bộ nông nghiệp"),
    "ngân hàng nhà nước": ("ngân hàng nhà nước", "nhnn"),
    "tòa án nhân dân tối cao": ("tòa án nhân dân tối cao", "toà án nhân dân tối cao"),
    "viện kiểm sát nhân dân tối cao": ("viện kiểm sát nhân dân tối cao",),
    "ttxvn": ("thông tấn xã việt nam", "ttxvn"),
    "dự báo khí tượng thủy văn": (
        "trung tâm dự báo khí tượng thủy văn quốc gia",
        "trung tâm dự báo khí tượng thuỷ văn quốc gia",
        "trung tâm dự báo khí tượng thủy văn",
        "trung tâm dự báo khí tượng thuỷ văn",
    ),
    "tổng cục hải quan": ("tổng cục hải quan", "cục hải quan"),
    "cục hàng không": ("cục hàng không việt nam", "cục hàng không"),
    "bảo hiểm xã hội việt nam": ("bảo hiểm xã hội việt nam",),
}

# Quét biến thể DÀI trước: "phó thủ tướng chính phủ" phải được nhận trước
# "thủ tướng", và phần văn bản đã khớp bị tiêu thụ để tên ngắn nằm lồng bên
# trong không khớp lại thành một cơ quan khác.
_ORG_VARIANTS: tuple[tuple[str, str], ...] = tuple(
    sorted(
        ((variant, canonical) for canonical, variants in _ORG_ALIASES.items() for variant in variants),
        key=lambda pair: len(pair[0]),
        reverse=True,
    )
)


def _normalize(text: str) -> str:
    """Chuẩn hoá NFC + hạ chữ thường + co khoảng trắng.

    NFC là cần thiết: tiếng Việt tổ hợp dấu (NFD) và tiếng Việt dựng sẵn
    (NFC) trông giống nhau khi in nhưng khác byte, nên so khớp chuỗi thô sẽ
    trượt nếu hai nguồn dùng hai cách mã hoá khác nhau.
    """
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text).lower())


def _digits_only(number_text: str) -> str:
    return re.sub(r"\D", "", number_text)


def _is_distinctive_number(number_text: str) -> bool:
    """Số có đủ "hiếm" để dùng làm khoá nguồn gốc?

    Đạt nếu thoả MỘT trong hai: (a) có ít nhất 3 chữ số có nghĩa, hoặc
    (b) giá trị >= 1.000.

    Ngưỡng 3 chữ số chọn theo quan sát: trị số báo chí dẫn nguyên từ nguồn
    gốc gần như luôn có độ chính xác 3 chữ số (8,18% — 409 người), còn số
    được làm tròn cho dễ đọc (50%, 8,1%) thì hai bài độc lập cũng dễ trùng
    nhau một cách vô nghĩa. Nhánh (b) để không loại oan các số lớn tròn
    ("85.000 tỷ") — chỉ 2 chữ số có nghĩa nhưng vẫn rất đặc thù.
    """
    significant = _digits_only(number_text).strip("0")
    if len(significant) >= 3:
        return True
    # Hoặc đủ lớn: "85.000 tỷ" chỉ có 2 chữ số có nghĩa nhưng vẫn là trị số
    # đặc thù. Quy tắc phải tính theo GIÁ TRỊ chứ không theo cách viết, để
    # "85.000" và "85000" cho cùng kết luận (hồi quy: trước đây dạng có dấu
    # phân nhóm được nhận vô điều kiện, dạng không dấu bị loại).
    return int(_canonical_number(number_text)) >= 1000


def _canonical_number(number_text: str) -> str:
    """Đưa ``85.000`` và ``85000`` về cùng một dạng để khớp được với nhau."""
    return _digits_only(number_text).lstrip("0") or "0"


def _statistic_keys(text: str) -> set[str]:
    keys: set[str] = set()

    for match in _PERCENT_RE.finditer(text):
        raw = match.group(1)
        if _is_distinctive_number(raw):
            keys.add(f"so:pct:{raw.replace('.', ',')}")

    for pattern in (_GROUPED_NUMBER_RE, _EN_GROUPED_NUMBER_RE):
        for match in pattern.finditer(text):
            raw = match.group(0)
            if _is_distinctive_number(raw):
                keys.add(f"so:num:{_canonical_number(raw)}")

    for match in _INT_WITH_UNIT_RE.finditer(text):
        raw = match.group(1)
        if _is_distinctive_number(raw):
            keys.add(f"so:num:{_canonical_number(raw)}")

    for match in _DECIMAL_RE.finditer(text):
        raw = match.group(0)
        if not _is_distinctive_number(raw):
            continue
        # "8,18%" đã sinh khoá so:pct — không sinh thêm so:dec cho cùng trị
        # số, tránh hai khoá trùng nghĩa làm nhiễu trường detail của cạnh.
        if f"so:pct:{raw}" in keys:
            continue
        keys.add(f"so:dec:{raw}")

    return keys


def _date_tokens(text: str) -> set[str]:
    """Mốc thời gian đã chuẩn hoá, kèm biến thể ngày/tháng.

    Một bài ghi ``05/4/2025``, bài kia ghi ``ngày 5/4`` — sinh thêm biến thể
    ``dd/mm`` cho ngày đầy đủ để hai cách viết vẫn khớp nhau được.
    """
    tokens: set[str] = set()
    for day, month, year in _DATE_FULL_RE.findall(text):
        tokens.add(f"{int(day):02d}/{int(month):02d}/{year}")
        tokens.add(f"{int(day):02d}/{int(month):02d}")
    for day, month in _DATE_DAY_MONTH_RE.findall(text):
        tokens.add(f"{int(day):02d}/{int(month):02d}")
    return tokens


def _organizations(text: str) -> set[str]:
    """Tên chuẩn của các cơ quan được nhắc trong ``text`` (quét tiêu thụ)."""
    remaining = text
    found: set[str] = set()
    for variant, canonical in _ORG_VARIANTS:
        if variant in remaining:
            found.add(canonical)
            remaining = remaining.replace(variant, " ")
    return found


def _organization_keys(text: str) -> set[str]:
    """Khoá ``cq:`` — chỉ sinh khi có ĐỒNG THỜI cơ quan và mốc thời gian.

    Ràng buộc "đồng thời" là chỗ đánh đổi độ nhạy lấy độ chính xác: riêng tên
    cơ quan thì quá phổ biến trong tin tức Việt Nam (rất nhiều bài nhắc "Bộ
    Tài chính" mà chẳng dẫn lại nguồn nào của bộ này), còn riêng ngày tháng
    thì mọi bài cùng ngày đều trùng nhau.
    """
    orgs = _organizations(text)
    if not orgs:
        return set()
    dates = _date_tokens(text)
    if not dates:
        return set()
    return {f"cq:{org}|{date}" for org in orgs for date in dates}


def extract_origin_keys(text: str) -> set[str]:
    """Tập khoá nguồn gốc rút từ ``text``.

    Hai bằng chứng có giao khoá khác rỗng được coi là dẫn lại cùng một tài
    liệu gốc. Trả về tập rỗng nếu không tìm được dấu hiệu nào — khi đó tín
    hiệu ``common_source`` không phát biểu gì về cặp đó (không phải khẳng
    định chúng độc lập).
    """
    if not text:
        return set()
    normalized = _normalize(text)
    keys: set[str] = set()
    for match in _DOC_NUMBER_RE.finditer(normalized):
        # Cắt dấu câu ở cuối: "Công văn 412/TTg-TCCV." ở cuối câu sẽ bắt kèm
        # dấu chấm, làm khoá lệch khỏi cùng số hiệu viết giữa câu — tức là
        # trượt đúng loại khoá có độ chính xác cao nhất.
        number = re.sub(r"\s*", "", match.group(1)).strip("./-")
        if number:
            keys.add(f"vb:{number}")
    keys |= _statistic_keys(normalized)
    keys |= _organization_keys(normalized)
    return keys
