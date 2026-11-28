"""Biến thể prompt bóc tách (bước 3) và cách so khớp trích dẫn — chọn THEO HỒ SƠ
MÔ HÌNH (``llm.report.prompt_boc_tach`` / ``llm.report.so_khop_trich_dan``).

Vì sao cần (08/11/2026, phát lại CBAM trên cùng 113 nguồn, cùng 30 lượt đọc):

=================  ========  ==============  ==============
                   Claude    qwen3.8-flash   qwen3.7-plus
=================  ========  ==============  ==============
mục thô            141       102             67
nguồn trả rỗng     10/30     4/30            12/30
bị loại (không     10%       35%             28%
nguyên văn)
=================  ========  ==============  ==============

Prompt gốc được viết và đo với Claude (19/09/2026). Qwen đọc nó theo hai cách
sai khác nhau: Flash ghép/viết lại trích dẫn, Plus quá dè dặt (trả rỗng cả
nguồn có liên quan). 9/36 trích dẫn bị loại của Flash chỉ lệch khoảng trắng,
Unicode hoặc dấu câu.

Nguyên tắc: **không sửa prompt gốc** — các lần chạy Claude trước đó vẫn so
sánh được. Biến thể mới là lựa chọn thêm. Trong CÙNG một thí nghiệm, mọi cấu
hình phải dùng cùng một (prompt, cách so khớp); hai giá trị này được ghi vào
``model_versions`` của mỗi lần chạy.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Optional

from ..preprocessing.vietnamese_text import normalize_diacritics

PROMPT_GOC = """\
Bạn đọc một tài liệu nguồn và rút ra các nhận định (claim) có liên quan đến
CÂU HỎI NGHIÊN CỨU được nêu trong phần đầu tin nhắn, kèm đoạn trích NGUYÊN
VĂN từ tài liệu làm bằng chứng cho mỗi nhận định.

Quy tắc bắt buộc:
  - "quote" PHẢI là đoạn trích nguyên văn từ tài liệu (không diễn giải lại,
    không tự bịa) — đây là yêu cầu quan trọng nhất, vì trích dẫn bịa đặt là
    rủi ro đã ghi nhận ở các hệ thống dùng LLM tổng hợp (Walters & Wilder, 2023).
  - Mức liên quan xét theo CÂU HỎI NGHIÊN CỨU GỐC, không theo việc khớp từ
    khoá của truy vấn con. Truy vấn con chỉ dùng để phân loại nhận định.
  - "sub_query_id": chọn truy vấn con khớp nhất trong danh sách. Nếu nhận
    định liên quan đến câu hỏi gốc nhưng không truy vấn con nào khớp, đặt null.
  - Nếu tài liệu không chứa thông tin nào giúp trả lời câu hỏi gốc, trả về
    danh sách "items" rỗng.

Trả lời bằng JSON:
{"items": [{"sub_query_id": "..." hoặc null, "claim": "...", "quote": "..."}, ...]}
"""

PROMPT_CHAT = """\
Bạn đọc một tài liệu nguồn và rút ra MỌI nhận định (claim) có liên quan đến
CÂU HỎI NGHIÊN CỨU được nêu trong phần đầu tin nhắn, kèm đoạn trích NGUYÊN
VĂN từ tài liệu làm bằng chứng cho mỗi nhận định.

1. Rút đủ, không dè dặt:
  - Một tài liệu có liên quan thường có 3–8 nhận định. Lấy mọi thông tin giúp
    trả lời câu hỏi gốc, kể cả khi chỉ trả lời MỘT PHẦN: số liệu, mốc thời
    gian, quy định/chính sách, tác động, nguyên nhân, giải pháp, ý kiến của cơ
    quan hoặc chuyên gia.
  - Mức liên quan xét theo CÂU HỎI GỐC, không theo việc khớp từ khoá của truy
    vấn con. Truy vấn con chỉ dùng để phân loại.
  - CHỈ trả "items" rỗng khi tài liệu hoàn toàn không nói gì về chủ đề của câu
    hỏi (lạc đề, quảng cáo, trang lỗi, chỉ có menu).

2. "quote" phải chép NGUYÊN VĂN — yêu cầu quan trọng nhất:
  - Sao chép từng ký tự một đoạn LIỀN MẠCH trong tài liệu, dài 1–2 câu.
  - KHÔNG ghép hai đoạn ở hai chỗ khác nhau, KHÔNG dùng "..." để rút gọn,
    KHÔNG sửa chính tả, KHÔNG dịch, KHÔNG đổi số liệu hay tên riêng.
  - Cần hai ý ở hai chỗ khác nhau thì tạo HAI mục riêng.
  - Trích dẫn sai nguyên văn sẽ bị hệ thống loại bỏ tự động.

3. "sub_query_id": chọn truy vấn con khớp nhất trong danh sách; nhận định liên
   quan câu hỏi gốc nhưng không khớp truy vấn con nào thì đặt null.

Trả lời bằng JSON:
{"items": [{"sub_query_id": "..." hoặc null, "claim": "...", "quote": "..."}, ...]}
"""

# chat2 (08/11/2026): chạy "Max bóc tách + Claude viết" (run ab6b66a2) còn 3 câu
# lệch số liệu — cả 3 đều do NHẬN ĐỊNH Max viết chứa chi tiết không có trong
# trích dẫn (ngày 16/5/2023, "Năm 2023"), hoặc là nhận định "meta" kiểu "tài
# liệu này không đề cập đến thép" mà Claude đưa nguyên vào báo cáo.
PROMPT_CHAT2 = PROMPT_CHAT.replace(
    """  - CHỈ trả "items" rỗng khi tài liệu hoàn toàn không nói gì về chủ đề của câu
    hỏi (lạc đề, quảng cáo, trang lỗi, chỉ có menu).
""",
    """  - Trả "items" rỗng khi tài liệu không nói gì về chủ đề của câu hỏi (lạc đề,
    quảng cáo, trang lỗi, chỉ có menu). KHÔNG tạo nhận định mô tả chính tài liệu
    (vd "Tài liệu này không đề cập đến…", "Bài viết chỉ nói về…") — nhận định
    phải là thông tin VỀ CHỦ ĐỀ, không phải nhận xét về nguồn.
""",
).replace(
    """3. "sub_query_id":""",
    """3. "claim" chỉ được diễn đạt lại nội dung CÓ TRONG "quote" của chính mục đó:
  - KHÔNG thêm năm, ngày tháng, số liệu, tên riêng lấy từ chỗ khác trong tài
    liệu hay từ hiểu biết riêng. Trích dẫn ghi "trong 9 tháng" thì nhận định
    không được viết "9 tháng đầu năm 2024".
  - Cần chi tiết đó thì chọn quote khác có chứa nó.

4. "sub_query_id":""",
)
assert PROMPT_CHAT2 != PROMPT_CHAT and "KHÔNG tạo nhận định mô tả" in PROMPT_CHAT2 and "4. \"sub_query_id\"" in PROMPT_CHAT2

BIEN_THE = {"goc": PROMPT_GOC, "chat": PROMPT_CHAT, "chat2": PROMPT_CHAT2}

# Biến thể nào bật bộ lọc nhận định meta. Chỉ chat2: goc/chat giữ đúng hành vi
# cũ để các lần chạy trước tái lập được.
LOC_META = {"chat2"}

_TU_THAN = re.compile(
    r"\b(tài liệu|bài viết|văn bản|bài báo|trang|nguồn|đoạn trích)\s+(này|được cung cấp|trên)\b"
    r"|^bằng chứng được cung cấp|\bthis (document|article|page|source|text)\b",
    re.I,
)
_PHU_DINH = re.compile(
    r"không\s+(hề\s+)?(đề cập|nhắc|nói|liên quan|có thông tin|chứa|bàn)|chỉ\s+(nói|đề cập|tập trung)"
    r"|\b(does not|doesn't|do not) (mention|discuss|address|contain)|\bno information\b",
    re.I,
)


def la_nhan_dinh_meta(claim: str) -> bool:
    """Nhận định nói về CHÍNH tài liệu ("tài liệu này không đề cập…") thay vì
    về chủ đề. Cần CẢ tự tham chiếu lẫn phủ định/giới hạn — câu "Quy định
    không đề cập sản phẩm hạ nguồn" là nhận định thật, không bị bắt."""
    c = unicodedata.normalize("NFC", claim or "")
    return bool(_TU_THAN.search(c) and _PHU_DINH.search(c))


def prompt_boc_tach(ten: Optional[str]) -> str:
    """Prompt hệ thống của bước 3 theo tên biến thể; None/rỗng → ``goc``."""
    ten = (ten or "goc").strip()
    if ten not in BIEN_THE:
        raise ValueError(f"prompt_boc_tach = {ten!r} không có (có: {sorted(BIEN_THE)})")
    return BIEN_THE[ten]


# --- So khớp trích dẫn ------------------------------------------------------

_TU = re.compile(r"[^\W_]+", re.UNICODE)


def _chuan(t: str) -> str:
    return normalize_diacritics(unicodedata.normalize("NFC", t)).lower()


def khop_chinh_xac(quote: str, van_ban: str) -> Optional[str]:
    """Hành vi gốc, giữ NGUYÊN từng phép biến đổi: chuỗi con sau
    ``normalize_diacritics`` + chữ thường (không thêm NFC, để các lần chạy cũ
    và mới với ``chinh_xac`` cho cùng kết quả)."""
    return quote if normalize_diacritics(quote).lower() in normalize_diacritics(van_ban).lower() else None


def khop_noi_long(quote: str, van_ban: str) -> Optional[str]:
    """Khớp theo DÃY TỪ liên tiếp, bỏ qua khoảng trắng, Unicode và dấu câu.

    Trả về ĐOẠN GỐC trong ``van_ban`` (không phải chuỗi mô hình viết), để
    trích dẫn hiển thị trong báo cáo luôn là chữ thật của nguồn. Không nới
    lỏng về NỘI DUNG: mọi từ phải có mặt, đúng thứ tự, liền nhau — trích dẫn
    ghép hai câu xa nhau hoặc đổi một chữ vẫn bị loại.
    """
    q = [_chuan(m.group(0)) for m in _TU.finditer(quote)]
    if not q:
        return None
    tu_vb = list(_TU.finditer(van_ban))
    vb = [_chuan(m.group(0)) for m in tu_vb]
    n = len(q)
    dau = q[0]
    for i in range(len(vb) - n + 1):
        if vb[i] == dau and vb[i:i + n] == q:
            return van_ban[tu_vb[i].start(): tu_vb[i + n - 1].end()]
    return None


CACH_KHOP = {"chinh_xac": khop_chinh_xac, "noi_long": khop_noi_long}


def ham_so_khop(ten: Optional[str]):
    ten = (ten or "chinh_xac").strip()
    if ten not in CACH_KHOP:
        raise ValueError(f"so_khop_trich_dan = {ten!r} không có (có: {sorted(CACH_KHOP)})")
    return CACH_KHOP[ten]
