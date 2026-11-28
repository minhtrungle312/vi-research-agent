"""Khôi phục chữ â/Â bị xoá trong văn bản tiếng Việt (14/11/2026).

Lỗi: một số văn bản API tìm kiếm trả về bị xoá đúng chữ "â"/"Â" KHÔNG dấu
("tư nhân" → "tư nhn", "châu Âu" → "chu u"); các chữ ấ ầ ẩ ẫ ậ còn nguyên. Tải
lại trang (search/sua_mat_ky_tu.py) chỉ sửa được ~62% nguồn có bằng chứng: trang
chặn bot, trả rỗng hoặc trả trang khác. Module này khôi phục trực tiếp trên văn
bản:

* Ứng viên: với mỗi từ, chèn "â" vào từng vị trí bên trong từ.
* Chấm: log P(từ) + log P(từ trước, từ) + log P(từ, từ sau) − 2·log P(từ),
  đếm từ kho văn bản tiếng Việt SẠCH (các nguồn có chữ â của các lần chạy).
* Chỉ thay khi phương án có â thắng phương án giữ nguyên với biên ``bien``.
* Chữ hoa: từ viết hoa toàn bộ → "Â"; chèn ở đầu từ → theo cách viết phổ biến
  nhất trong kho ("u" → "Âu").

Chỉ áp cho văn bản có dấu hiệu lỗi (``mat_chu_a_mu``): văn bản bình thường
không bao giờ bị đụng tới.
"""
from __future__ import annotations

import gzip
import json
import math
import re
import unicodedata
from bisect import bisect_left
from collections import Counter
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Iterable, Optional

TU = re.compile(r"[^\W\d_]+")
MAC_DINH = Path(__file__).resolve().parents[3] / "data" / "khoi_phuc_a" / "mo_hinh.json.gz"
_BIEN_MAC_DINH = 1.0


def _nfc(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def xoa_a(s: str) -> str:
    """Tái tạo lỗi: xoá mọi chữ â/Â không dấu."""
    return _nfc(s).replace("â", "").replace("Â", "")


@dataclass
class MoHinh:
    uni: dict[str, int]
    bi: dict[str, int]                    # khoá "trước\tsau"
    hoa: dict[str, str] = field(default_factory=dict)   # từ (thường) → cách viết phổ biến nhất
    tong: int = 1

    def dem(self, w: str) -> int:
        # Dạng không có nguyên âm ("nhn", "ngn") là sản phẩm của chính lỗi này
        # lọt vào kho đếm qua văn bản lỗi một phần — không tính là từ thật.
        return 0 if not _NGUYEN_AM.search(w) else self.uni.get(w, 0)

    def p1(self, w: str) -> float:
        return math.log((self.dem(w) + 0.1) / self.tong)

    def p2(self, a: str, b: str) -> float:
        """log P(b | a), nội suy với P(b) — không ưu tiên từ hiếm khi cặp chưa gặp."""
        if not a or not b:
            return 0.0
        ua = self.dem(a)
        pb = (self.dem(b) + 0.1) / self.tong
        bi = self.bi.get(f"{a}\t{b}", 0) if ua and self.dem(b) else 0
        return math.log((0.7 * bi / ua if ua else 0.0) + 0.3 * pb)


def xay_mo_hinh(van_ban: Iterable[str], toi_thieu: int = 2) -> MoHinh:
    """Đếm từ đơn + cặp từ từ văn bản SẠCH (có chữ â). Chỉ giữ cặp có liên quan
    tới từ chứa â hoặc dạng đã xoá â của nó — đủ cho việc chấm, nhỏ gọn."""
    uni: Counter = Counter()
    bi: Counter = Counter()
    kieu: dict[str, Counter] = {}
    for t in van_ban:
        tu = TU.findall(_nfc(t))
        thap = [w.lower() for w in tu]
        uni.update(thap)
        bi.update(zip(thap, thap[1:]))
        for w, l in zip(tu, thap):
            if "â" in l:
                kieu.setdefault(l, Counter())[w] += 1
    co_a = {w for w in uni if "â" in w and uni[w] >= toi_thieu}
    lien_quan = co_a | {w.replace("â", "") for w in co_a}
    uni_g = {w: c for w, c in uni.items() if c >= toi_thieu}
    bi_g = {f"{a}\t{b}": c for (a, b), c in bi.items() if c >= toi_thieu and (a in lien_quan or b in lien_quan)}
    hoa = {w: kieu[w].most_common(1)[0][0] for w in co_a if w in kieu}
    return MoHinh(uni=uni_g, bi=bi_g, hoa=hoa, tong=sum(uni.values()))


def luu(mh: MoHinh, path: Path = MAC_DINH) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", encoding="utf-8") as f:
        json.dump(dict(uni=mh.uni, bi=mh.bi, hoa=mh.hoa, tong=mh.tong), f, ensure_ascii=False)


@lru_cache(maxsize=4)
def nap(path: str = str(MAC_DINH)) -> MoHinh:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        d = json.load(f)
    return MoHinh(**d)


_NGUYEN_AM = re.compile(r"[aăâeêioôơuưyáàảãạắằẳẵặấầẩẫậéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)
_DAU = ("ngh", "ng", "nh", "ch", "gh", "gi", "kh", "ph", "qu", "th", "tr",
        "b", "c", "d", "đ", "g", "h", "k", "l", "m", "n", "p", "r", "s", "t", "v", "x", "")
_CUOI_SAU_A = ("ng", "m", "n", "p", "t", "c", "u", "y", "")


def _ung_vien(w: str, mh: MoHinh) -> list[tuple[int, str]]:
    """(vị trí chèn, dạng thường có â). Chỉ khi từ có ĐÚNG cấu trúc
    phụ âm đầu + [â] + phụ âm/bán âm cuối — â là nguyên âm duy nhất của âm
    tiết, nên từ đã có nguyên âm khác (vien, thong, dan) không bao giờ bị chèn."""
    l = w.lower()
    if w.isupper() and len(w) <= 3:       # VN, CP, DN, TP: viết tắt
        return []
    if len(l) == 1 and l != "u":          # "n", "m" đơn lẻ: đơn vị, ký hiệu; chỉ "u" (Âu)
        return []
    ra = []
    for dau in _DAU:
        # âm đệm "u" sau phụ âm đầu: tuân, xuân, huân (không áp cho "qu", đã có u)
        for dem in (("", "u") if dau not in ("qu", "") else ("",)):
            truoc = dau + dem
            if l.startswith(truoc) and l[len(truoc):] in _CUOI_SAU_A:
                c = truoc + "â" + l[len(truoc):]
                if c != "â" and c in mh.uni and (len(truoc), c) not in ra:
                    ra.append((len(truoc), c))
    return ra


@dataclass
class KetQua:
    van_ban: str
    chen: list[int]                      # vị trí (trong văn bản GỐC) đã chèn một ký tự
    so_tu_sua: int

    def vi_tri_moi(self, i: int) -> int:
        """Đổi vị trí trong văn bản gốc sang văn bản mới (chèn tại i tính vào sau i)."""
        return i + bisect_left(self.chen, i)


def khoi_phuc(van_ban: str, mh: Optional[MoHinh] = None, bien: float = _BIEN_MAC_DINH) -> KetQua:
    """Khôi phục â/Â. Trả văn bản mới + vị trí chèn để ánh xạ trích dẫn."""
    mh = mh or nap()
    van_ban = _nfc(van_ban)
    tu = list(TU.finditer(van_ban))
    thap = [m.group(0).lower() for m in tu]
    chon: dict[int, tuple[int, str]] = {}   # chỉ số từ → (vị trí chèn, dạng mới thường)
    def _trong_url(m) -> bool:
        a = van_ban[m.start() - 1] if m.start() else " "
        b = van_ban[m.end(): m.end() + 2]
        return a in "./@\\_-" or (b[:1] in "./@_" and b[1:2].isalnum())

    uv_cua = {k: ([] if _trong_url(m) else _ung_vien(m.group(0), mh)) for k, m in enumerate(tu)}
    uv_cua = {k: v for k, v in uv_cua.items() if v}
    # Hai lượt: lượt 2 dùng từ lân cận ĐÃ khôi phục ở lượt 1 làm ngữ cảnh
    # ("chu u" → lượt 1 "châu u" → lượt 2 "châu Âu").
    for _luot in range(2):
        hien = [chon[k][1] if k in chon else w for k, w in enumerate(thap)]
        chon_moi: dict[int, tuple[int, str]] = {}
        for k, uv in uv_cua.items():
            w = thap[k]
            truoc = hien[k - 1] if k else ""
            sau = hien[k + 1] if k + 1 < len(hien) else ""

            def diem(f: str, truoc=truoc, sau=sau) -> float:
                # bigram trên cửa sổ (trước, từ, sau): P(từ | trước) · P(sau | từ)
                return (mh.p2(truoc, f) if truoc else mh.p1(f)) + (mh.p2(f, sau) if sau else 0.0)

            goc = diem(w)
            tot = max(uv, key=lambda x: diem(x[1]))
            if diem(tot[1]) - goc >= bien:
                chon_moi[k] = tot
        chon = chon_moi
    if not chon:
        return KetQua(van_ban, [], 0)
    phan, chen, dau = [], [], 0
    for k, (i, f) in sorted(chon.items()):
        m = tu[k]
        w = m.group(0)
        if w.isupper() and len(w) > 1:
            ky = "Â"
        elif i == 0:
            # chữ hoa đầu từ đã mất cùng chữ Â: lấy cách viết phổ biến trong kho
            ky = "Â" if (mh.hoa.get(f, f)[:1] == "Â" or w[:1].isupper()) else "â"
            if ky == "Â":
                w = w[:1].lower() + w[1:]
        else:
            ky = "â"
        pos = m.start() + i
        phan.append(van_ban[dau:m.start()])
        phan.append(w[:i] + ky + w[i:])
        dau = m.end()
        chen.append(pos)
    phan.append(van_ban[dau:])
    return KetQua("".join(phan), chen, len(chon))


def khoi_phuc_trich_dan(quote: str, van_ban_goc: str, kq_van_ban: KetQua, mh: Optional[MoHinh] = None) -> str:
    """Trích dẫn của văn bản đã khôi phục: lấy đúng đoạn tương ứng nếu trích
    dẫn nằm nguyên văn trong văn bản gốc (giữ quan hệ nguyên văn); không thì
    khôi phục riêng trích dẫn."""
    q, g = _nfc(quote), _nfc(van_ban_goc)
    i = g.find(q)
    if i >= 0:
        return kq_van_ban.van_ban[kq_van_ban.vi_tri_moi(i): kq_van_ban.vi_tri_moi(i + len(q))]
    return khoi_phuc(q, mh).van_ban


def khoi_phuc_nguon(sources, evidence=None, mh: Optional[MoHinh] = None) -> dict:
    """Khôi phục TẠI CHỖ ``raw_text`` của các nguồn có dấu hiệu mất â (và trích
    dẫn của các bằng chứng thuộc nguồn đó, giữ quan hệ nguyên văn). Trả thống kê."""
    from ..search.sua_mat_ky_tu import mat_chu_a_mu

    mh = mh or nap()
    tk = {"so_nguon_khoi_phuc_a": 0, "so_tu_khoi_phuc_a": 0, "so_trich_dan_khoi_phuc_a": 0}
    theo_nguon: dict = {}
    for e in evidence or []:
        theo_nguon.setdefault(e.source_id, []).append(e)
    for s in sources:
        if not mat_chu_a_mu(s.raw_text):
            continue
        goc = s.raw_text
        kq = khoi_phuc(goc, mh)
        if not kq.so_tu_sua:
            continue
        s.raw_text = kq.van_ban
        s.retrieved_via = f"{s.retrieved_via or ''}+khoi_phuc_a"
        tk["so_nguon_khoi_phuc_a"] += 1
        tk["so_tu_khoi_phuc_a"] += kq.so_tu_sua
        for e in theo_nguon.get(s.id, []):
            moi = khoi_phuc_trich_dan(e.quote, goc, kq, mh)
            if moi and moi != e.quote:
                e.quote = moi
                tk["so_trich_dan_khoi_phuc_a"] += 1
    return tk
