"""Tín hiệu phụ thuộc dựa trên NGUỒN GỐC, không dựa trên nội dung (15/11/2026).

Vì sao cần: các cặp nguồn đưa vào đo đều được chọn vì **cùng ủng hộ một nhận
định**, nên mọi tín hiệu bề mặt (cosine, trùng con số, trùng chủ đề) đều xuất
hiện ở cả cặp phụ thuộc lẫn cặp độc lập. Đo trên 180 cặp nhãn mù: "trùng số
hiếm giữa hai trích dẫn" cho độ nhạy 0,62 nhưng độ đặc hiệu 0,42 — Youden J =
0,046, tức gần như không mang thông tin. Bộ phát hiện hiện tại cũng vậy
(nhạy 0,617 · đặc hiệu 0,423 · J = 0,04).

Ba tín hiệu ở đây hỏi câu khác: *hai bài có cùng một đường đi của thông tin
không?*

* ``trung_nguyen_van`` — hai bài dùng chung câu chữ (đăng lại, dịch máy từ
  cùng bản, chép đoạn). Đo bằng tỷ lệ trùng cụm 8 từ và chuỗi trùng dài nhất.
* ``dan_nguon`` — bài này dẫn bài kia: liên kết ``<a href>`` trỏ sang miền bên
  kia, tên toà soạn bên kia xuất hiện trong bài, hoặc mẫu "Theo <tên>".
* ``cung_van_ban_goc`` — hai bài cùng dẫn một văn bản/báo cáo cụ thể: số hiệu
  văn bản pháp quy (``59/2026/TT-BGDĐT``), hoặc tên tài liệu trong ngoặc kép.

Mỗi hàm trả ``(bool, chi_tiet)`` để còn dò lại được vì sao một cặp bị gắn cờ.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Iterable, Optional

# --- chuẩn hoá -------------------------------------------------------------

_TU = re.compile(r"\w+", re.UNICODE)


def _tu(text: str) -> list[str]:
    return _TU.findall(unicodedata.normalize("NFC", text or "").lower())


def _cum(words: list[str], n: int = 8) -> set[str]:
    return {" ".join(words[i : i + n]) for i in range(max(0, len(words) - n + 1))}


# --- 1. trùng nguyên văn ---------------------------------------------------


def trung_nguyen_van(a: str, b: str, *, n: int = 8, nguong: float = 0.12) -> tuple[bool, dict]:
    """Hai văn bản dùng chung câu chữ.

    ``containment`` = |cụm chung| / |cụm của bên NGẮN hơn| — không dùng Jaccard
    vì một bên thường là bài đầy đủ còn bên kia là bản rút gọn.
    """
    ta, tb = _tu(a), _tu(b)
    ca, cb = _cum(ta, n), _cum(tb, n)
    if not ca or not cb:
        return False, {"containment": None, "ly_do": "thiếu văn bản"}
    chung = ca & cb
    ct = len(chung) / min(len(ca), len(cb))
    return ct >= nguong, {"containment": round(ct, 4), "so_cum_chung": len(chung),
                          "cum_ngan_nhat": min(len(ca), len(cb))}


# --- 2. dẫn nguồn ----------------------------------------------------------

_A_HREF = re.compile(r'<a\b[^>]*href\s*=\s*["\']([^"\']+)["\']', re.I)
_NGU_CANH_TRUOC = re.compile(
    r"(?:theo|dẫn nguồn|nguồn[:\s]|dẫn theo|dẫn lại|trích từ|trích dẫn|tin từ|đưa tin trên|đăng trên|dẫn tin)\s*$",
    re.I,
)
_NGU_CANH_SAU = re.compile(
    r"\s*(?:cho biết|đưa tin|dẫn lời|thông tin|cho hay|viết|tường thuật|dẫn nguồn|đăng tải|phản ánh)",
    re.I,
)


def _mien(url: str) -> str:
    if "//" not in url:
        return ""
    return re.sub(r"^www\.", "", url.split("/")[2]).lower()


def _goc_mien(url: str) -> str:
    """'vnexpress' từ 'vnexpress.net'; 'sggp' từ 'en.sggp.org.vn'."""
    m = _mien(url)
    if not m:
        return ""
    phan = [p for p in m.split(".") if p not in ("com", "net", "org", "vn", "gov", "edu", "www", "info", "co")]
    return max(phan, key=len) if phan else ""


def dan_nguon(
    text_a: str,
    url_b: str,
    *,
    html_a: str = "",
    ten_bao_b: Optional[Iterable[str]] = None,
) -> tuple[bool, dict]:
    """Bài A có dẫn bài/báo B không."""
    mb, gb = _mien(url_b), _goc_mien(url_b)
    chi_tiet: dict = {"mien_b": mb}
    if not mb:
        return False, chi_tiet
    if html_a:
        lk = [u for u in _A_HREF.findall(html_a) if mb in u.lower()]
        if lk:
            chi_tiet["lien_ket"] = lk[:3]
            return True, chi_tiet
    low = (text_a or "").lower()
    ten = {t.lower() for t in (ten_bao_b or []) if t}
    if gb and len(gb) >= 4:
        ten.add(gb)
    # Nhắc tên suông KHÔNG tính là dẫn nguồn: báo điện tử nhắc tên nhau trong
    # box tin liên quan, chân trang, tên tác giả. Đo trên 400 cặp đối chứng âm
    # (hai câu hỏi khác nhau, độc lập theo cấu trúc): khớp tên suông gắn cờ
    # 4,2% số cặp. Vì vậy tên phải nằm trong NGỮ CẢNH dẫn nguồn.
    for t in sorted(ten):
        if not t or t not in low:
            continue
        for m in re.finditer(re.escape(t), low):
            truoc = low[max(0, m.start() - 40): m.start()]
            sau = low[m.end(): m.end() + 40]
            if _NGU_CANH_TRUOC.search(truoc) or _NGU_CANH_SAU.match(sau):
                chi_tiet["ten_bao"] = t
                chi_tiet["ngu_canh"] = (truoc[-25:] + "⟦" + t + "⟧" + sau[:25]).strip()
                return True, chi_tiet
    return False, chi_tiet


def ban_do_ten_bao(tieu_de_theo_url: dict[str, str]) -> dict[str, set[str]]:
    """Suy tên toà soạn từ phần đuôi của ``<title>`` các bài cùng miền.

    Tiêu đề báo Việt thường là "Nội dung bài - Tên báo" hoặc "… | Tên báo".
    Lấy đoạn cuối xuất hiện ở ÍT NHẤT hai bài của cùng miền, để không nhận nhầm
    một cụm chỉ có trong một tiêu đề.
    """
    from collections import Counter, defaultdict

    dem: dict[str, Counter] = defaultdict(Counter)
    for url, td in tieu_de_theo_url.items():
        m = _mien(url)
        if not m or not td:
            continue
        for sep in ("|", " - ", " – ", " — "):
            if sep in td:
                duoi = td.rsplit(sep, 1)[-1].strip()
                if 3 <= len(duoi) <= 40:
                    dem[m][duoi.lower()] += 1
                break
    ra = {m: {t for t, n in c.items() if n >= 2} for m, c in dem.items()}
    return {m: t for m, t in ra.items() if t}


# --- 3. cùng văn bản gốc ---------------------------------------------------

_MA_VB = re.compile(
    r"(?:nghị định|thông tư|quyết định|nghị quyết|luật|chỉ thị|công văn|thông báo"
    r"|decree|circular|decision|resolution|directive|official letter)\s*"
    r"(?:số|no\.?)?\s*(\d{1,4}\s*[/-]\s*\d{4}(?:\s*[/-]\s*[A-ZĐ][A-ZĐ\-]{1,})?)",
    re.I,
)
# Mã trần kiểu "168/2026/NĐ-CP" đứng một mình — bản tiếng Anh thường viết
# "168/2026/ND-CP" không dấu, nên so sau khi bỏ dấu (15/11/2026: 89/154 cặp phụ
# thuộc của tập test là cặp xuyên ngữ, nơi trùng nguyên văn không dùng được).
_MA_TRAN = re.compile(r"\b(\d{1,4}\s*/\s*\d{4}\s*/\s*[A-ZĐ][A-ZĐ\-]{1,})\b")
_TRONG_NGOAC = re.compile(r"[\"“”']([^\"“”']{12,80})[\"“”']")


def _bo_dau(s: str) -> str:
    s = unicodedata.normalize("NFD", s).replace("Đ", "D").replace("đ", "d")
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def _ma_van_ban(text: str) -> set[str]:
    t = text or ""
    ra = {re.sub(r"\s+", "", m).upper() for m in _MA_VB.findall(t)}
    ra |= {re.sub(r"\s+", "", m).upper() for m in _MA_TRAN.findall(t)}
    # So không dấu: "59/2026/TT-BGDĐT" (Việt) và "59/2026/TT-BGDDT" (Anh).
    return {_bo_dau(m) for m in ra}


def cung_van_ban_goc(a: str, b: str) -> tuple[bool, dict]:
    """Hai bài cùng dẫn một văn bản/tài liệu cụ thể."""
    ma = _ma_van_ban(a) & _ma_van_ban(b)
    if ma:
        return True, {"ma_van_ban": sorted(ma)[:3]}
    na = {s.strip().lower() for s in _TRONG_NGOAC.findall(a or "")}
    nb = {s.strip().lower() for s in _TRONG_NGOAC.findall(b or "")}
    chung = na & nb
    if chung:
        return True, {"ten_tai_lieu": sorted(chung)[:2]}
    return False, {}


# --- gộp -------------------------------------------------------------------


def tin_hieu_provenance(
    *,
    text_a: str,
    text_b: str,
    url_a: str,
    url_b: str,
    html_a: str = "",
    html_b: str = "",
    ten_bao: Optional[dict[str, set[str]]] = None,
    nguong_trung: float = 0.12,
) -> dict:
    """Ba tín hiệu cho MỘT cặp nguồn; ``bat`` = có ít nhất một tín hiệu."""
    tb = ten_bao or {}
    tv, ct_tv = trung_nguyen_van(text_a, text_b, nguong=nguong_trung)
    d1, ct_d1 = dan_nguon(text_a, url_b, html_a=html_a, ten_bao_b=tb.get(_mien(url_b)))
    d2, ct_d2 = dan_nguon(text_b, url_a, html_a=html_b, ten_bao_b=tb.get(_mien(url_a)))
    vb, ct_vb = cung_van_ban_goc(text_a, text_b)
    return {
        "trung_nguyen_van": tv,
        "dan_nguon": d1 or d2,
        "cung_van_ban_goc": vb,
        "bat": bool(tv or d1 or d2 or vb),
        "chi_tiet": {"trung": ct_tv, "dan_a_b": ct_d1, "dan_b_a": ct_d2, "van_ban": ct_vb},
    }
