"""Đo nhất quán song ngữ Việt–Anh của báo cáo (luận văn mục 6.9) — OFFLINE.

Mỗi câu báo cáo có ``text_vi`` và ``text_en`` sinh trong CÙNG một lượt gọi mô
hình và dùng CHUNG ``evidence_ids``. Ba phép đo:

1. **Bảo toàn số liệu**: mọi con số của bản Việt phải có trong bản Anh và
   ngược lại. Dùng lại bộ chuẩn hoá của ``report/verify.py`` (hai quy ước dấu
   thập phân, tách ngày, tên tháng và số bằng chữ tiếng Anh), thêm quy đổi đơn
   vị lớn (nghìn/triệu/tỷ ↔ thousand/million/billion/trillion).
2. **Bám bảng thuật ngữ**: mỗi lần một thuật ngữ trong bảng (lõi + lĩnh vực
   được phép vào prompt) xuất hiện ở bản Việt, bản Anh của CÙNG câu có chứa
   từ tương ứng không — từ chính, ``en_khac`` hoặc chữ viết tắt trong ngoặc;
   so sau khi đưa về gốc từ thô (took/take, competitive/compete không gộp
   được bằng quy tắc này — xem phần đọc tay).
3. **Bảo toàn trích dẫn**: theo cấu trúc — hai bản dùng chung ``evidence_ids``
   nên số trích dẫn luôn bằng nhau; hàm ``trich_dan_markdown`` kiểm lại trên
   tệp Markdown xuất ra.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Iterable, Optional

from ..report import verify as V

_DON_VI = {
    "nghìn": 1e3, "ngàn": 1e3, "triệu": 1e6, "tỷ": 1e9, "tỉ": 1e9,
    "thousand": 1e3, "million": 1e6, "millions": 1e6, "billion": 1e9, "billions": 1e9,
    "trillion": 1e12, "mn": 1e6, "bn": 1e9, "k": 1e3, "m": 1e6, "b": 1e9,
}
_SO_DON_VI = re.compile(r"(\d[\d.,]*)\s*(" + "|".join(sorted(_DON_VI, key=len, reverse=True)) + r")\b", re.I)
_NGHIN_TY = re.compile(r"(\d[\d.,]*)\s*nghìn\s+tỷ", re.I)


def _ra(x: float) -> str:
    return f"{x:.10g}"


def kho_so(van_ban: str) -> set[str]:
    """Mọi dạng chuẩn hoá của các con số trong văn bản (kể cả số đã nhân đơn vị)."""
    kho = V._kho_so_cua_trich_dan([van_ban])
    for m in _SO_DON_VI.finditer(van_ban):
        for d in V._chuan_hoa_so(m.group(1)):
            kho.add(_ra(float(d) * _DON_VI[m.group(2).lower()]))
    for m in _NGHIN_TY.finditer(van_ban):
        for d in V._chuan_hoa_so(m.group(1)):
            kho.add(_ra(float(d) * 1e12))
    return kho


def _so_kem_quy_doi(van_ban: str) -> list[tuple[str, set[str]]]:
    """Các số của câu; số đứng trước đơn vị lớn có thêm dạng đã nhân."""
    ds = V._cac_so(van_ban)
    them: dict[str, set[str]] = {}
    for m in _SO_DON_VI.finditer(van_ban):
        tho = m.group(1).rstrip(".,")
        them.setdefault(tho, set()).update(_ra(float(d) * _DON_VI[m.group(2).lower()]) for d in V._chuan_hoa_so(tho))
    return [(t, d | them.get(t, set())) for t, d in ds]


def lech_so(text_vi: str, text_en: str) -> tuple[list[str], list[str]]:
    """(số của bản Việt không thấy ở bản Anh, số của bản Anh không thấy ở bản Việt)."""
    kv, ke = kho_so(text_vi or ""), kho_so(text_en or "")
    thieu_en = [t for t, d in _so_kem_quy_doi(text_vi or "") if not (d & ke)]
    thieu_vi = [t for t, d in _so_kem_quy_doi(text_en or "") if not (d & kv)]
    return thieu_en, thieu_vi


# --- thuật ngữ ---------------------------------------------------------------

_DUNG = {"the", "a", "an", "of", "to", "for", "and", "in", "on", "by", "with", "etc"}


def _goc(w: str) -> str:
    w = w.lower()
    for hau in ("ational", "ization", "ations", "ation", "ments", "ment", "ities", "ity", "ings", "ing",
                "ives", "ive", "ies", "ied", "ers", "er", "ed", "es", "s", "al", "e"):
        if len(w) - len(hau) >= 3 and w.endswith(hau):
            return w[: -len(hau)] + ("y" if hau in ("ies", "ied") else "")
    return w


def _tu(van_ban: str) -> list[str]:
    van_ban = unicodedata.normalize("NFKC", van_ban).replace("’", "'")
    return [_goc(w) for w in re.findall(r"[A-Za-z0-9]+", van_ban) if w.lower() not in _DUNG]


def bien_the_en(muc: dict | str) -> list[list[str]]:
    """Các cách viết tiếng Anh chấp nhận được của một thuật ngữ (đã đưa về gốc từ)."""
    if isinstance(muc, str):
        ds = [muc]
    else:
        ds = [muc.get("en", "")] + list(muc.get("en_khac") or [])
    ra: list[list[str]] = []
    for s in ds:
        trong = re.findall(r"\(([^)]*)\)", s)
        ngoai = re.sub(r"\([^)]*\)", " ", s)
        for x in [ngoai] + [t for t in trong if re.fullmatch(r"[A-Z][A-Za-z]{1,9}", t.strip())]:
            for phan in re.split(r"[;/|]", x):
                t = _tu(phan)
                if t and t not in ra:
                    ra.append(t)
    return ra


def _cung_tu(a: str, b: str) -> bool:
    """Gốc từ thô + so 5 ký tự đầu cho từ dài: financial/finance,
    graduation/graduate, competitive/compete. Từ ngắn phải trùng gốc."""
    return a == b or (len(a) >= 5 and len(b) >= 5 and a[:5] == b[:5])


def _co_day(dai: list[str], ngan: list[str]) -> bool:
    n = len(ngan)
    return any(all(_cung_tu(dai[i + j], ngan[j]) for j in range(n)) for i in range(len(dai) - n + 1))


def co_thuat_ngu(text_en: str, bien_the: list[list[str]]) -> bool:
    t = _tu(text_en or "")
    return any(_co_day(t, b) for b in bien_the)


def _co_trong_cau_vi(vi: str, text_vi: str) -> bool:
    """Thuật ngữ VIẾT HOA trong bảng ("Điều" = Article, "Điểm" = Point, "Quy
    định") chỉ khớp khi viết hoa và KHÔNG đứng đầu câu — chữ thường là từ
    thường ("điều kiện", "thời điểm"). Bản đầu khớp không phân biệt hoa thường:
    phần lớn lần "lệch" của "Điều"/"Điểm" là khớp nhầm như vậy."""
    vi = unicodedata.normalize("NFC", vi.strip())
    mau = r"(?<![^\W\d_])" + re.escape(vi).replace(r"\ ", r"\s+") + r"(?![^\W\d_])"
    if vi[:1].isupper():
        return any(m.start() > 0 and not re.search(r"[.:;!?\n]\s*[\"“(]?\s*$", text_vi[:m.start()])
                   for m in re.finditer(mau, text_vi))
    return re.search(mau, text_vi, re.I) is not None


def thuat_ngu_trong_cau(text_vi: str, glossary) -> list[tuple[str, list[list[str]]]]:
    """(thuật ngữ Việt, biến thể Anh) cho mọi thuật ngữ của bảng có trong câu."""
    ra: list[tuple[str, list[list[str]]]] = []
    text_vi = unicodedata.normalize("NFC", text_vi or "")
    ung_vien = [(vi, en) for vi, en in glossary.items()]
    ung_vien += [(m["vi"], m) for m in glossary.thuat_ngu_linh_vuc_trong(text_vi, toi_da=10 ** 6) if m["vi"] not in glossary]
    for vi, en in ung_vien:
        if _co_trong_cau_vi(vi, text_vi):
            ra.append((vi, bien_the_en(en)))
    # cụm dài trước đã bao cụm ngắn ("kinh tế tư nhân" ⊃ "kinh tế"): bỏ cụm nằm trong cụm khác
    ten = [v for v, _ in ra]
    return [(v, b) for v, b in ra if not any(v != w and v.lower() in w.lower() for w in ten)]


def do_cau(cau: dict, glossary) -> dict:
    thieu_en, thieu_vi = lech_so(cau.get("text_vi", ""), cau.get("text_en", ""))
    tn = thuat_ngu_trong_cau(cau.get("text_vi", ""), glossary) if glossary is not None else []
    khop = [v for v, b in tn if co_thuat_ngu(cau.get("text_en", ""), b)]
    return dict(
        so_vi=len(V._cac_so(cau.get("text_vi", ""))), so_en=len(V._cac_so(cau.get("text_en", ""))),
        thieu_o_en=thieu_en, thieu_o_vi=thieu_vi,
        thuat_ngu=[v for v, _ in tn], thuat_ngu_khop=khop,
        so_trich_dan=len(cau.get("evidence_ids") or []),
    )


def trich_dan_markdown(md: str) -> Optional[tuple[int, int]]:
    """(số dấu [n] ở phần tiếng Việt, ở phần tiếng Anh) nếu tệp có tách hai phần."""
    m = re.search(r"\n#+\s*(English|Bản tiếng Anh|English version)\b", md, re.I)
    if not m:
        return None
    dem = lambda s: len(re.findall(r"\[\d+(?:[,–-]\s*\d+)*\]", s))
    return dem(md[: m.start()]), dem(md[m.start():])


def tong_hop(dong: Iterable[dict]) -> dict:
    dong = list(dong)
    co_so = [d for d in dong if d["so_vi"] or d["so_en"]]
    lan_tn = sum(len(d["thuat_ngu"]) for d in dong)
    return dict(
        so_cau=len(dong),
        cau_co_so=len(co_so),
        cau_so_khop_hai_chieu=sum(1 for d in co_so if not d["thieu_o_en"] and not d["thieu_o_vi"]),
        cau_thieu_so_o_en=sum(1 for d in co_so if d["thieu_o_en"]),
        cau_thua_so_o_en=sum(1 for d in co_so if d["thieu_o_vi"]),
        lan_thuat_ngu=lan_tn,
        lan_thuat_ngu_khop=sum(len(d["thuat_ngu_khop"]) for d in dong),
    )
