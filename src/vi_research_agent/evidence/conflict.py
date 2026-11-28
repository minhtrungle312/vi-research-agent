"""Phát hiện bất đồng giữa các bằng chứng — mặt còn thiếu của EEC/IR.

Đồ thị phụ thuộc trả lời câu hỏi "mấy nguồn này có thực sự độc lập không";
nó không trả lời "mấy nguồn này có nói cùng một thứ không". Hai bằng chứng
mâu thuẫn hiện được cộng vào cùng một Claim y như hai bằng chứng đồng thuận,
nên EEC cao lại *che* mất tranh cãi thay vì phơi ra.

Quy trình hai tầng, cố ý:

1. **Lọc ứng viên bằng luật** (``tim_cap_ung_vien``) — rẻ, thiên về recall,
   không gọi LLM. Bắt hai tín hiệu quan sát được trên mặt chữ: số liệu lệch
   nhau, và cặp từ trái nghĩa (tăng/giảm, cấm/cho phép...).
2. **Phân xử bằng model chấm điểm** (``phan_xu_cap``) — đắt, thiên về
   precision, chạy trên tối đa ``max_pairs`` cặp đã lọc.

Tách hai tầng để (a) chi phí token có trần cứng, không phụ thuộc số bằng
chứng thu được, và (b) mỗi tầng đánh giá riêng được khi gán nhãn: tầng 1 đo
recall (có bỏ sót cặp mâu thuẫn nào không), tầng 2 đo precision (có gọi
nhầm cặp đồng thuận thành mâu thuẫn không).

Model phân xử lấy từ ``get_scoring_llm()`` chứ không dùng model viết báo
cáo: model vừa viết vừa tự chấm mâu thuẫn trong bài mình viết là đúng loại
thiên vị mà mục 5.5 đề cương tách hai model để tránh.
"""
from __future__ import annotations

import logging
import re
from collections import Counter, defaultdict
from itertools import combinations
from typing import Optional

from ..llm.base import LLMClient, LLMMessage
from ..models.schemas import (
    Claim,
    DependencyEdge,
    EvidenceConflict,
    ExtractedEvidence,
    Source,
)

logger = logging.getLogger(__name__)

# Cặp từ trái nghĩa hay gặp trong tin tức/chính sách tiếng Việt. Danh sách
# ngắn có chủ đích: đây chỉ là bộ lọc ứng viên, thêm từ làm tăng recall và
# tăng chi phí tầng 2, chứ không làm sai kết quả cuối (tầng 2 phân xử).
_CAP_TRAI_NGHIA: tuple[tuple[str, str], ...] = (
    ("tăng", "giảm"),
    ("cho phép", "cấm"),
    ("bắt buộc", "tự nguyện"),
    ("áp dụng", "hoãn"),
    ("xác nhận", "bác bỏ"),
    ("có hiệu lực", "hết hiệu lực"),
    ("thành công", "thất bại"),
    ("ủng hộ", "phản đối"),
)

_RE_SO = re.compile(r"\d[\d.,]*\s*%?")


def _chuan_hoa_so(chuoi: str) -> Optional[float]:
    """Đổi chuỗi số kiểu Việt Nam sang float.

    ``1.000.000`` là một triệu (dấu chấm ngăn nghìn) còn ``1,5`` là một phẩy
    năm (dấu phẩy thập phân) — ngược với quy ước tiếng Anh. Đọc nhầm quy ước
    này biến một con số thành con số khác hẳn rồi báo là "lệch", nên phải xử
    lý trước khi so sánh.
    """
    s = chuoi.strip().rstrip("%").strip()
    if not s:
        return None
    s = s.replace(".", "") if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", s) else s
    s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def _tap_so(text: str) -> set[float]:
    ra: set[float] = set()
    for m in _RE_SO.finditer(text):
        v = _chuan_hoa_so(m.group())
        if v is not None:
            ra.add(v)
    return ra


def _tin_hieu_lech_so(a: str, b: str) -> bool:
    """Hai đoạn cùng nói về số nhưng không chia sẻ con số nào."""
    sa, sb = _tap_so(a), _tap_so(b)
    if not sa or not sb:
        return False
    return not (sa & sb)


def _tin_hieu_trai_nghia(a: str, b: str) -> bool:
    la, lb = a.lower(), b.lower()
    for x, y in _CAP_TRAI_NGHIA:
        if (x in la and y in lb) or (y in la and x in lb):
            return True
    return False


def tim_cap_ung_vien(
    claims: list[Claim],
    evidence: list[ExtractedEvidence],
    edges: list[DependencyEdge],
    *,
    max_pairs: int = 20,
) -> list[tuple[ExtractedEvidence, ExtractedEvidence]]:
    """Lọc các cặp bằng chứng đáng nghi là mâu thuẫn.

    Ba điều kiện loại trừ, mỗi điều kiện vì một lý do khác nhau:

    * **Cùng một nguồn** — một bài tự nói ngược mình thì đó là chuyện của
      bài đó, không phải bất đồng giữa các nguồn, và người đọc không có
      cách nào xử lý thông tin đó.
    * **Có cạnh phụ thuộc nối hai bên** — hai bằng chứng đã bị đồ thị kết
      luận là trùng nội dung (chép lại/dịch lại). Chúng lệch nhau thường là
      do trích khác đoạn chứ không phải hai bên tranh luận.
    * **Khác nhánh kế hoạch** — bất đồng chỉ có nghĩa khi hai bên đang trả
      lời cùng một câu hỏi. Gom theo ``sub_query_id``, lùi về ``claim_id``
      khi bước 3 không gắn được nhánh nào.

    Trả về tối đa ``max_pairs`` cặp, sắp thứ tự xác định (cặp trúng cả hai
    tín hiệu trước) để chạy lại cùng dữ liệu cho cùng kết quả.
    """
    if max_pairs <= 0 or len(evidence) < 2:
        return []

    claim_by_id = {c.id: c for c in claims}
    canh_trung = {frozenset((e.source_a, e.source_b)) for e in edges}

    nhom: dict[str, list[ExtractedEvidence]] = defaultdict(list)
    for ev in evidence:
        claim = claim_by_id.get(ev.claim_id)
        if claim is None:
            continue
        nhom[claim.sub_query_id or f"claim:{claim.id}"].append(ev)

    cham: list[tuple[int, str, str, ExtractedEvidence, ExtractedEvidence]] = []
    for khoa in sorted(nhom):
        for a, b in combinations(sorted(nhom[khoa], key=lambda e: e.id), 2):
            if a.source_id == b.source_id:
                continue
            if frozenset((a.id, b.id)) in canh_trung:
                continue
            diem = int(_tin_hieu_lech_so(a.quote, b.quote)) + int(
                _tin_hieu_trai_nghia(a.quote, b.quote)
            )
            if diem:
                cham.append((-diem, a.id, b.id, a, b))

    cham.sort(key=lambda t: t[:3])
    return [(t[3], t[4]) for t in cham[:max_pairs]]


# --- Cách chọn cặp "ngu_nghia" (10/11/2026) ---------------------------------
#
# Vì sao (đợt ghi50, 50 câu): cách "goc" cho 485–677 ứng viên mỗi câu, gần như
# tất cả cùng điểm 1, rồi cắt 20 cặp theo THỨ TỰ ID (hash → gần như ngẫu nhiên).
# KT-04 (khởi công 12/2026 vs 12/2027) và KT-05 (biểu thuế từ 01/01/2026 vs
# 01/7/2026) có mâu thuẫn thật mà 0 cặp nào tới được model phân xử. Thêm vào:
# tín hiệu "lệch số" cũ tắt khi hai đoạn cùng chứa năm 2026.
#
# Cách mới: (1) tín hiệu MỐC THỜI GIAN hiểu ngày/tháng/quý/năm; (2) tín hiệu
# lệch số bỏ qua năm và các con số thuộc mốc thời gian; (3) xếp theo độ giống
# nội dung (cosine embedding BGE-M3 đã lưu) — mâu thuẫn thật là hai đoạn nói về
# CÙNG một việc nhưng khác chi tiết; (4) mỗi bằng chứng góp tối đa
# ``toi_da_moi_bang_chung`` cặp để danh sách không bị một đoạn chiếm hết.
# Kiểm offline trên 6 câu có mâu thuẫn đã biết: 5/6 có cặp đúng trong 60 cặp
# đầu (cách "goc": 3/6 trong 20 cặp, KT-04 và KT-05 bằng 0).

_RE_NGAY = re.compile(
    r"(?:ngày\s*)?(\d{1,2})\s*(?:/|-|\.|\s+tháng\s+)(\d{1,2})\s*(?:/|-|\.|\s+năm\s+)((?:19|20)\d{2})"
)
_RE_THANG = re.compile(
    r"tháng\s*(\d{1,2})\s*(?:/|-|\s+năm\s+)((?:19|20)\d{2})|\b(\d{1,2})/((?:19|20)\d{2})\b"
)
_RE_QUY = re.compile(r"quý\s*(IV|I{1,3}|[1-4])\s*(?:/|\s+năm\s+)((?:19|20)\d{2})", re.I)
_RE_NAM = re.compile(r"(?<![\d/.,])((?:19|20)\d{2})(?![\d/.,%])")
_LA_MA = {"I": 1, "II": 2, "III": 3, "IV": 4}


def _moc_thoi_gian(text: str) -> tuple[set[tuple], set[int], list[tuple[int, int]]]:
    """(mốc cấp tháng/quý, các năm đứng riêng, khoảng ký tự đã thuộc về mốc)."""
    t = text.lower()
    moc: set[tuple] = set()
    vung: list[tuple[int, int]] = []
    for m in _RE_NGAY.finditer(t):
        d, mo, y = int(m[1]), int(m[2]), int(m[3])
        if 1 <= mo <= 12 and 1 <= d <= 31:
            moc.add(("m", y, mo))
            vung.append(m.span())
    for m in _RE_THANG.finditer(t):
        if any(s <= m.start() < e for s, e in vung):
            continue
        mo, y = (int(m[1]), int(m[2])) if m[1] else (int(m[3]), int(m[4]))
        if 1 <= mo <= 12:
            moc.add(("m", y, mo))
            vung.append(m.span())
    for m in _RE_QUY.finditer(t):
        q = _LA_MA.get(m[1].upper()) or int(m[1])
        moc.add(("q", int(m[2]), q))
        vung.append(m.span())
    nam = {int(m[1]) for m in _RE_NAM.finditer(t) if not any(s <= m.start() < e for s, e in vung)}
    return moc, nam, vung


def _tin_hieu_lech_moc(a: str, b: str) -> bool:
    """Hai đoạn cùng nêu mốc thời gian (tháng/quý, hoặc chỉ năm) nhưng không
    chung mốc nào. Mốc tháng so với mốc quý thì quy tháng về quý."""
    ma, ya, _ = _moc_thoi_gian(a)
    mb, yb, _ = _moc_thoi_gian(b)
    if ma and mb:
        if ma & mb:
            return False
        quy = lambda s: {("q", x[1], (x[2] - 1) // 3 + 1) if x[0] == "m" else x for x in s}  # noqa: E731
        co_quy = any(x[0] == "q" for x in ma | mb)
        return not (co_quy and (quy(ma) & quy(mb)))
    if ya and yb and not (ma or mb):
        return not (ya & yb)
    return False


def _so_ngoai_moc(text: str) -> set[float]:
    _, _, vung = _moc_thoi_gian(text)
    ra: set[float] = set()
    for m in _RE_SO.finditer(text.lower()):
        if any(s <= m.start() < e for s, e in vung):
            continue
        v = _chuan_hoa_so(m.group())
        if v is None or (1900 <= v <= 2100 and float(v).is_integer()):
            continue
        ra.add(v)
    return ra


def _tin_hieu_lech_so_ngoai_moc(a: str, b: str) -> bool:
    sa, sb = _so_ngoai_moc(a), _so_ngoai_moc(b)
    return bool(sa and sb and not (sa & sb))


def tim_cap_ung_vien_ngu_nghia(
    claims: list[Claim],
    evidence: list[ExtractedEvidence],
    edges: list[DependencyEdge],
    *,
    max_pairs: int = 60,
    cos_toi_thieu: float = 0.45,
    toi_da_moi_bang_chung: int = 6,
) -> list[tuple[ExtractedEvidence, ExtractedEvidence]]:
    """Như ``tim_cap_ung_vien`` (cùng ba điều kiện loại trừ), nhưng xếp theo
    độ giống nội dung. Bằng chứng thiếu embedding thì không xét (không đoán)."""
    import numpy as np

    if max_pairs <= 0 or len(evidence) < 2:
        return []
    claim_by_id = {c.id: c for c in claims}
    canh_trung = {frozenset((e.source_a, e.source_b)) for e in edges}
    nhom: dict[str, list[ExtractedEvidence]] = defaultdict(list)
    for ev in evidence:
        claim = claim_by_id.get(ev.claim_id)
        if claim is None or not ev.embedding:
            continue
        nhom[claim.sub_query_id or f"claim:{claim.id}"].append(ev)

    cham: list[tuple[float, str, str, ExtractedEvidence, ExtractedEvidence]] = []
    for khoa in sorted(nhom):
        evs = sorted(nhom[khoa], key=lambda e: e.id)
        if len(evs) < 2:
            continue
        E = np.asarray([e.embedding for e in evs], dtype=float)
        E /= np.linalg.norm(E, axis=1, keepdims=True) + 1e-12
        S = E @ E.T
        for i, j in combinations(range(len(evs)), 2):
            a, b = evs[i], evs[j]
            if a.source_id == b.source_id or frozenset((a.id, b.id)) in canh_trung:
                continue
            cos = float(S[i, j])
            if cos < cos_toi_thieu:
                continue
            diem = (
                int(_tin_hieu_lech_moc(a.quote, b.quote))
                + int(_tin_hieu_lech_so_ngoai_moc(a.quote, b.quote))
                + int(_tin_hieu_trai_nghia(a.quote, b.quote))
            )
            if diem:
                # Cosine là trục chính; tín hiệu chỉ cộng nhẹ (tối đa 0,2) để
                # cặp trúng nhiều tín hiệu nhưng lạc đề không vượt cặp cùng việc.
                cham.append((min(diem, 2) * 0.1 + cos, a.id, b.id, a, b))

    cham.sort(key=lambda t: (-t[0], t[1], t[2]))
    dem: Counter = Counter()
    ra: list[tuple[ExtractedEvidence, ExtractedEvidence]] = []
    for _, _, _, a, b in cham:
        if dem[a.id] >= toi_da_moi_bang_chung or dem[b.id] >= toi_da_moi_bang_chung:
            continue
        ra.append((a, b))
        dem[a.id] += 1
        dem[b.id] += 1
        if len(ra) >= max_pairs:
            break
    return ra


_PROMPT_PHAN_XU = """\
Bạn đối chiếu từng cặp trích dẫn và quyết định hai bên có THỰC SỰ mâu thuẫn
về nội dung hay không.

KHÔNG phải mâu thuẫn:
  - Hai bên nói về hai thời điểm, hai địa bàn, hai đối tượng khác nhau.
  - Một bên nói chi tiết hơn bên kia nhưng không phủ định bên kia.
  - Số liệu khác nhau vì đơn vị hoặc phạm vi thống kê khác nhau.

LÀ mâu thuẫn:
  - so_lieu: cùng một đại lượng, cùng phạm vi, nhưng hai con số khác nhau.
  - ket_luan: hai bên đưa ra kết luận ngược nhau về cùng một việc.
  - thoi_diem: hai bên nêu hai mốc thời gian khác nhau cho cùng một sự kiện.

Chỉ dựa vào chữ trong hai trích dẫn, không dùng kiến thức bên ngoài. Không
phán xử bên nào đúng — chỉ mô tả hai bên lệch nhau ở điểm nào.

Trả lời bằng JSON:
{
  "ket_qua": [
    {"pair_id": "...", "mau_thuan": true, "loai": "so_lieu",
     "mo_ta": "một câu tiếng Việt nói rõ hai bên lệch ở đâu"},
    {"pair_id": "...", "mau_thuan": false}
  ]
}
"""

# Biến thể "co_ngay" (10/11/2026). Đánh giá ghi50 (130 cặp, đọc tay 27): chỉ
# khoảng 25–35% là mâu thuẫn thật; khoảng 35–40% là THÔNG TIN ĐÃ CẬP NHẬT (dự
# báo IMF cũ vs mới, "dự kiến" vs chính thức, EU AI Act bị lùi lịch) — người đọc
# cần biết nhưng gọi là "mâu thuẫn" thì sai; phần còn lại là làm tròn (8,18% vs
# 8,2%) hoặc kịch bản của hai báo cáo khác nhau. Prompt cũ không cho model biết
# ngày đăng nên không thể phân biệt.
_PROMPT_PHAN_XU_CO_NGAY = """\
Bạn đối chiếu từng cặp trích dẫn. Mỗi bên có kèm NGÀY ĐĂNG nếu nguồn tự khai.

KHÔNG phải mâu thuẫn (mau_thuan=false):
  - Hai bên nói về hai thời điểm, địa bàn, đối tượng, chỉ số khác nhau.
  - Một bên nói chi tiết hơn bên kia nhưng không phủ định bên kia.
  - Số liệu khác vì đơn vị hoặc phạm vi thống kê khác nhau.
  - Hai con số chỉ khác do LÀM TRÒN (8,18% và 8,2%; 1,19 triệu và 1,2 triệu).
  - Dự báo/kịch bản của HAI tổ chức hoặc hai báo cáo khác nhau (mỗi bên tự
    nói đúng con số của tổ chức mình).

Nếu hai bên nói về CÙNG một việc nhưng khác nhau, chọn đúng một loại:
  - cap_nhat: một bên là thông tin CŨ HƠN — dự kiến, dự thảo, đề xuất, kế hoạch
    trước đó, dự báo trước của cùng tổ chức — và bên kia là thông tin MỚI HƠN
    hoặc CHÍNH THỨC (dựa vào ngày đăng, hoặc chữ "dự kiến", "đề xuất", "mới
    nhất", "điều chỉnh", "lùi", "nâng dự báo"). Ghi bên nào mới hơn.
  - so_lieu: cùng đại lượng, cùng phạm vi, cùng thời điểm công bố, hai con số
    khác nhau vượt mức làm tròn.
  - thoi_diem: hai mốc thời gian khác nhau cho cùng một sự kiện, và KHÔNG thấy
    dấu hiệu bên nào là thông tin cũ.
  - ket_luan: hai kết luận/nhận định ngược nhau về cùng một việc.

Chỉ dựa vào chữ trong hai trích dẫn và ngày đăng, không dùng kiến thức bên
ngoài. Không phán xử bên nào đúng.

Trả lời bằng JSON:
{
  "ket_qua": [
    {"pair_id": "...", "mau_thuan": true, "loai": "cap_nhat", "moi_hon": "B",
     "mo_ta": "một câu tiếng Việt nói rõ hai bên lệch ở đâu"},
    {"pair_id": "...", "mau_thuan": true, "loai": "so_lieu", "moi_hon": null,
     "mo_ta": "..."},
    {"pair_id": "...", "mau_thuan": false}
  ]
}
"""

_PROMPT_THEO_TEN = {"goc": _PROMPT_PHAN_XU, "co_ngay": _PROMPT_PHAN_XU_CO_NGAY}


def _ngay_dang(src: Optional[Source]) -> str:
    if src is None or not src.published_at:
        return "không rõ ngày đăng"
    return f"đăng {src.published_at.date().isoformat()}"


def _chi_lech_lam_tron(qa: str, qb: str) -> bool:
    """Mọi con số chỉ có ở một bên đều có số GẦN BẰNG ở bên kia (≤ 0,6% tương
    đối hoặc ≤ 0,05 tuyệt đối) — 8,18% vs 8,2%. Không có số thì False."""
    sa, sb = _so_ngoai_moc(qa), _so_ngoai_moc(qb)
    if not sa or not sb:
        return False
    lech_a, lech_b = [x for x in sa if x not in sb], [y for y in sb if y not in sa]
    if not lech_a and not lech_b:
        return False
    gan = lambda x, S: any(abs(x - y) <= max(0.051, 0.006 * abs(x)) for y in S)
    return all(gan(x, sb) for x in lech_a) and all(gan(y, sa) for y in lech_b)


def phan_xu_cap(
    cap: list[tuple[ExtractedEvidence, ExtractedEvidence]],
    claims: list[Claim],
    sources: list[Source],
    llm: LLMClient,
    *,
    prompt: str = "goc",
) -> list[EvidenceConflict]:
    """Hỏi model chấm điểm từng cặp ứng viên, trả về các cặp mâu thuẫn thật.

    ``prompt``: ``goc`` (trước 10/11/2026) | ``co_ngay`` (kèm ngày đăng mỗi bên,
    thêm loại ``cap_nhat``)."""
    if prompt not in _PROMPT_THEO_TEN:
        raise ValueError(f"prompt phân xử = {prompt!r} không có (có: {sorted(_PROMPT_THEO_TEN)})")
    if not cap:
        return []

    claim_by_id = {c.id: c for c in claims}
    source_by_id = {s.id: s for s in sources}
    theo_pair = {f"p{i}": (a, b) for i, (a, b) in enumerate(cap)}

    dong: list[str] = []
    for pid, (a, b) in theo_pair.items():
        ten_a = source_by_id[a.source_id].url if a.source_id in source_by_id else "?"
        ten_b = source_by_id[b.source_id].url if b.source_id in source_by_id else "?"
        if prompt == "co_ngay":
            ng_a, ng_b = _ngay_dang(source_by_id.get(a.source_id)), _ngay_dang(source_by_id.get(b.source_id))
            dong.append(
                f"[pair_id={pid}]\n  A ({ten_a}; {ng_a}): {a.quote}\n  B ({ten_b}; {ng_b}): {b.quote}"
            )
        else:
            dong.append(
                f"[pair_id={pid}]\n  A ({ten_a}): {a.quote}\n  B ({ten_b}): {b.quote}"
            )

    payload = llm.complete_json(
        [LLMMessage(role="user", content="\n".join(dong))],
        system=_PROMPT_THEO_TEN[prompt],
        max_tokens=4096,
    )

    ra: list[EvidenceConflict] = []
    so_id_la = 0
    for item in payload.get("ket_qua", []):
        if not item.get("mau_thuan"):
            continue
        pid = item.get("pair_id")
        if pid not in theo_pair:
            so_id_la += 1
            continue
        a, b = theo_pair[pid]
        claim_ids = sorted({a.claim_id, b.claim_id})
        claim = claim_by_id.get(a.claim_id)
        ra.append(
            EvidenceConflict(
                sub_query_id=claim.sub_query_id if claim else None,
                claim_ids=claim_ids,
                evidence_id_a=a.id,
                evidence_id_b=b.id,
                source_url_a=source_by_id[a.source_id].url if a.source_id in source_by_id else "",
                source_url_b=source_by_id[b.source_id].url if b.source_id in source_by_id else "",
                loai=str(item.get("loai") or "ket_luan"),
                mo_ta=str(item.get("mo_ta") or ""),
                ben_moi_hon=(str(item.get("moi_hon")).strip().lower()
                             if str(item.get("moi_hon") or "").strip().upper() in ("A", "B") else None),
            )
        )
    if so_id_la:
        logger.warning("Phân xử bất đồng: %d pair_id lạ bị bỏ qua", so_id_la)
    return ra


def phat_hien_bat_dong(
    claims: list[Claim],
    evidence: list[ExtractedEvidence],
    edges: list[DependencyEdge],
    sources: list[Source],
    llm: LLMClient,
    *,
    max_pairs: int = 20,
    cach_chon: str = "goc",
    so_cap_moi_luot: int = 20,
    cos_toi_thieu: float = 0.45,
    toi_da_moi_bang_chung: int = 6,
    prompt_phan_xu: str = "goc",
    loc_lam_tron: bool = False,
    gop_trung: bool = False,
    thong_ke: Optional[dict] = None,
) -> list[EvidenceConflict]:
    """Chạy cả hai tầng. Ghi log số cặp vào/ra để đọc được tỉ lệ lọc.

    ``cach_chon``: ``goc`` (hành vi trước 10/11/2026, giữ để so sánh) hoặc
    ``ngu_nghia`` (``tim_cap_ung_vien_ngu_nghia``). Cặp được gửi phân xử theo
    lượt ``so_cap_moi_luot`` cặp; một lượt trả JSON hỏng thì bỏ lượt đó, đi
    tiếp (lỗi khác — gồm hết hạn mức — ném ra cho nơi gọi xử lý).
    """
    if cach_chon == "ngu_nghia":
        cap = tim_cap_ung_vien_ngu_nghia(
            claims, evidence, edges, max_pairs=max_pairs,
            cos_toi_thieu=cos_toi_thieu, toi_da_moi_bang_chung=toi_da_moi_bang_chung,
        )
    elif cach_chon == "goc":
        cap = tim_cap_ung_vien(claims, evidence, edges, max_pairs=max_pairs)
    else:
        raise ValueError(f"cach_chon = {cach_chon!r} không có (goc | ngu_nghia)")
    if not cap:
        return []
    buoc = max(1, so_cap_moi_luot)
    xung_dot: list[EvidenceConflict] = []
    luot_hong = 0
    for k in range(0, len(cap), buoc):
        try:
            xung_dot += phan_xu_cap(cap[k:k + buoc], claims, sources, llm, prompt=prompt_phan_xu)
        except ValueError as exc:
            luot_hong += 1
            logger.warning("Phân xử bất đồng: lượt %d hỏng JSON, bỏ qua (%s)", k // buoc + 1, exc)
    if luot_hong and luot_hong * buoc >= len(cap):
        raise ValueError(f"mọi lượt phân xử bất đồng đều hỏng JSON ({luot_hong} lượt)")
    so_lam_tron = so_trung = 0
    if loc_lam_tron:
        # 8,18% vs 8,2% (KT-03, ghi50): model vẫn gọi là mâu thuẫn dù prompt dặn.
        quote = {e.id: e.quote for e in evidence}
        giu = [c for c in xung_dot
               if not (c.loai == "so_lieu" and _chi_lech_lam_tron(quote.get(c.evidence_id_a, ""), quote.get(c.evidence_id_b, "")))]
        so_lam_tron = len(xung_dot) - len(giu)
        xung_dot = giu
    if gop_trung:
        # Cùng một cặp NHẬN ĐỊNH + cùng loại chỉ in một lần (KT-03: 18 cặp, 11 chủ
        # đề) — mỗi nhận định có nhiều trích dẫn nên một bất đồng hiện nhiều lần.
        da_co: set = set()
        giu = []
        for c in xung_dot:
            khoa = (frozenset(c.claim_ids), c.loai)
            if khoa in da_co:
                continue
            da_co.add(khoa)
            giu.append(c)
        so_trung = len(xung_dot) - len(giu)
        xung_dot = giu
    if thong_ke is not None:
        thong_ke.update(so_cap_ung_vien=len(cap), so_bo_vi_lam_tron=so_lam_tron, so_gop_trung=so_trung)
    logger.info(
        "Bất đồng (%s): %d cặp ứng viên -> %d cặp (bỏ %d làm tròn, gộp %d trùng)",
        cach_chon, len(cap), len(xung_dot), so_lam_tron, so_trung,
    )
    return xung_dot



# ---------------------------------------------------------------------------
# Lượt kiểm phạm vi (11/11/2026)
#
# Vì sao: đánh giá ghi50 vòng 3 (73 cặp "không thống nhất"): chỉ ~30% là mâu
# thuẫn thật, ~45–50% là KHÁC PHẠM VI (hai phiên bản PhoGPT, công suất thiết kế
# vs hiện đạt, mục tiêu vs dự báo, hai văn bản khác nhau). Lượt phân xử nhìn
# thấy hai số khác nhau về cùng chủ đề là kết luận mâu thuẫn. Lượt này chỉ chạy
# trên các cặp ĐÃ bị gọi là mâu thuẫn (vài cặp/run) và hỏi riêng một câu: hai
# bên có cùng đối tượng, cùng đại lượng, cùng thời kỳ không.
#
# Thử trên 73 cặp với claude-sonnet-5: in ra 23 cặp, ~87% đúng (thật hoặc cập
# nhật); bản prompt "không chắc thì bỏ" chỉ giữ 11 và bỏ sót 13/21 mâu thuẫn
# thật (UOB 7,5% vs 8,5%; nhãn AI hiệu lực 1/5 vs 1/3) — nên prompt dưới đây
# chỉ cho "khac_pham_vi" khi trích dẫn CHỈ RA được điểm khác.
# ---------------------------------------------------------------------------

_PROMPT_KIEM_PHAM_VI = """\
Mỗi mục là một cặp trích dẫn mà bước trước đã cho là MÂU THUẪN. Kiểm lại thật kỹ.
Với mỗi cặp, xét lần lượt:
 1. Hai bên có nói về CÙNG một đối tượng không (cùng tổ chức, cùng văn bản/phiên bản, cùng dự án, cùng địa bàn)?
 2. Có cùng một đại lượng/định nghĩa không (vd công suất thiết kế ≠ công suất hiện đạt; mục tiêu ≠ dự báo ≠ thực tế; tổng ≠ một nhóm con)?
 3. Có cùng thời kỳ/kỳ báo cáo không?
 4. Có phải một bên là thông tin cũ hơn (dự kiến, dự thảo, đề xuất, ước tính sơ bộ, dự báo trước) còn bên kia mới hơn/chính thức không?
Kết luận đúng MỘT:
 - "mau_thuan": cả 1–3 đều CÙNG và hai bên vẫn khẳng định khác nhau, không thấy bên nào là thông tin cũ;
 - "cap_nhat": cùng đối tượng/đại lượng nhưng một bên là thông tin cũ hơn (4);
 - "khac_pham_vi": khác ở 1, 2 hoặc 3 — KHÔNG mâu thuẫn;
 - "chi_tiet": một bên chỉ chi tiết hơn/bổ sung, không phủ định bên kia.
Chỉ chọn "khac_pham_vi" khi trích dẫn CHO THẤY RÕ hai bên khác đối tượng/đại lượng/thời kỳ (nêu được điểm khác đó trong ly_do). \
Nếu hai bên gọi cùng tên một đối tượng (cùng văn bản, tổ chức, dự án, kỳ thi, chỉ số) và nêu GIÁ TRỊ khác nhau cho cùng một thuộc tính \
(ngày hiệu lực, năm ban hành, số tỉnh, số thí sinh, mức dự báo của cùng tổ chức) mà không có dấu hiệu khác phạm vi thì đó là "mau_thuan" \
(hoặc "cap_nhat" nếu có dấu hiệu một bên cũ hơn).
Chỉ dựa vào chữ trong trích dẫn và ngày đăng. Với "cap_nhat", ghi "moi_hon": "A" hoặc "B" nếu xác định được. Trả JSON:
{"ket_qua": [{"pair_id": "p0", "ket_luan": "khac_pham_vi", "moi_hon": null, "ly_do": "<=20 từ"}]}"""

_KET_LUAN_KIEM = {"mau_thuan", "cap_nhat", "khac_pham_vi", "chi_tiet"}


def kiem_pham_vi(
    conflicts: list[EvidenceConflict],
    evidence: list[ExtractedEvidence],
    sources: list[Source],
    llm: LLMClient,
    *,
    so_cap_moi_luot: int = 10,
    thong_ke: Optional[dict] = None,
) -> tuple[list[EvidenceConflict], list[EvidenceConflict]]:
    """Kiểm lại các cặp loại mâu thuẫn (khác ``cap_nhat``). Trả (giữ, loại).

    * ``mau_thuan`` → giữ nguyên loại; ``cap_nhat`` → đổi loại sang cap_nhat
      (in ở mục "Thông tin đã thay đổi"); ``khac_pham_vi``/``chi_tiet`` → loại.
    * Lượt gọi hỏng (JSON hỏng, bị cắt): GIỮ các cặp của lượt đó, đánh dấu
      ``chua_kiem`` — lỗi ở lượt kiểm không được âm thầm xoá bất đồng.
    * Lỗi hết hạn mức thì ném ra để nơi gọi xử lý như lỗi bước phụ.
    """
    from ..llm.han_muc import la_loi_het_han_muc

    ev = {e.id: e for e in evidence}
    src = {s.id: s for s in sources}
    can = [c for c in conflicts if c.loai != "cap_nhat"]
    giu = [c for c in conflicts if c.loai == "cap_nhat"]
    loai: list[EvidenceConflict] = []
    tk = {"so_cap_kiem": len(can), "so_luot_kiem_hong": 0}
    for k in range(0, len(can), max(1, so_cap_moi_luot)):
        lo = can[k:k + so_cap_moi_luot]
        dong = []
        for j, c in enumerate(lo):
            a, b = ev.get(c.evidence_id_a), ev.get(c.evidence_id_b)
            na = _ngay_dang(src.get(a.source_id)) if a else "không rõ ngày đăng"
            nb = _ngay_dang(src.get(b.source_id)) if b else "không rõ ngày đăng"
            dong.append(f"[pair_id=p{j}]\n  A ({na}): {a.quote if a else ''}\n  B ({nb}): {b.quote if b else ''}")
        try:
            payload = llm.complete_json(
                [LLMMessage(role="user", content="\n".join(dong))],
                system=_PROMPT_KIEM_PHAM_VI,
                max_tokens=4096,
            )
            kq = {str(it.get("pair_id")): it for it in (payload or {}).get("ket_qua", []) if isinstance(it, dict)}
        except Exception as exc:  # noqa: BLE001
            if la_loi_het_han_muc(exc):
                raise
            tk["so_luot_kiem_hong"] += 1
            logger.warning("Lượt kiểm phạm vi hỏng (%s) — giữ %d cặp chưa kiểm", type(exc).__name__, len(lo))
            for c in lo:
                c.kiem_pham_vi = "chua_kiem"
            giu += lo
            continue
        for j, c in enumerate(lo):
            it = kq.get(f"p{j}") or {}
            kl = str(it.get("ket_luan") or "").strip().lower()
            if kl not in _KET_LUAN_KIEM:
                kl = "chua_kiem"
            c.kiem_pham_vi = kl
            c.ly_do_kiem = str(it.get("ly_do") or "")[:200]
            if kl in ("khac_pham_vi", "chi_tiet"):
                loai.append(c)
                continue
            if kl == "cap_nhat":
                c.loai = "cap_nhat"
                mh = str(it.get("moi_hon") or "").strip().upper()
                c.ben_moi_hon = mh.lower() if mh in ("A", "B") else c.ben_moi_hon
            giu.append(c)
    for kl in _KET_LUAN_KIEM | {"chua_kiem"}:
        tk[f"so_{kl}"] = sum(1 for c in can if c.kiem_pham_vi == kl)
    if thong_ke is not None:
        thong_ke.update(tk)
    # Giữ thứ tự ban đầu để báo cáo ổn định giữa các lần chạy.
    thu_tu = {c.id: i for i, c in enumerate(conflicts)}
    return sorted(giu, key=lambda c: thu_tu.get(c.id, 0)), loai



# ---------------------------------------------------------------------------
# Gộp theo chủ đề (11/11/2026)
#
# gop_trung chỉ gộp cặp có CÙNG cặp nhận định; ghi50 vẫn còn KT-05 4 mục cùng
# chuyện ngày hiệu lực thuế TNCN, PL-03 3 mục cùng mức phạt. Quy tắc cố ý thận
# trọng (ghép nhầm hai chủ đề còn tệ hơn lặp): hai cặp cùng nhóm khi CÓ CHUNG
# một trích dẫn và hai bên giống nhau (cosine ≥ nguong khi ghép A–A/B–B hoặc
# chéo), hoặc gần như trùng hẳn (≥ trung — cùng câu được bóc cho hai nhận định).
# ghi50: 74 → 60 mục, 11 nhóm đều đúng một chủ đề (đọc tay); dự báo ADB không
# bị gộp với WB/IMF (cosine ~0,79). Không gọi mô hình.
# ---------------------------------------------------------------------------


def _cos(u, v) -> float:
    import math

    tu = sum(a * b for a, b in zip(u, v))
    n = math.sqrt(sum(a * a for a in u)) * math.sqrt(sum(b * b for b in v))
    return tu / n if n else 0.0


def _khoa_trich(e: ExtractedEvidence) -> tuple:
    return (e.source_id, " ".join((e.quote or "").lower().split()))


def gan_nhom_chu_de(
    conflicts: list[EvidenceConflict],
    evidence: list[ExtractedEvidence],
    *,
    nguong: float = 0.80,
    trung: float = 0.95,
    chung_trich_dan: bool = False,
) -> int:
    """Đặt ``c.nhom`` cho mọi cặp (tại chỗ); trả số nhóm. ``cap_nhat`` và
    mâu thuẫn không bao giờ chung nhóm (in ở hai mục khác nhau).

    ``chung_trich_dan`` (13/11/2026): hai cặp CÙNG ``loai`` có chung một trích
    dẫn — cùng nguồn và cùng đoạn trích, kể cả khi là hai evidence id khác
    nhau của hai nhận định — cũng vào một nhóm."""
    ev = {e.id: e for e in evidence}
    n = len(conflicts)
    cha = list(range(n))

    def goc(i: int) -> int:
        while cha[i] != i:
            cha[i] = cha[cha[i]]
            i = cha[i]
        return i

    for i, j in combinations(range(n), 2):
        x, y = conflicts[i], conflicts[j]
        if (x.loai == "cap_nhat") != (y.loai == "cap_nhat"):
            continue
        ea = [ev.get(x.evidence_id_a), ev.get(x.evidence_id_b)]
        eb = [ev.get(y.evidence_id_a), ev.get(y.evidence_id_b)]
        if not all(e is not None for e in ea + eb):
            continue
        if not all(e.embedding for e in ea + eb):
            if chung_trich_dan and x.loai == y.loai and (
                {_khoa_trich(e) for e in ea} & {_khoa_trich(e) for e in eb}
            ):
                cha[goc(i)] = goc(j)
            continue
        m = [[_cos(p.embedding, q.embedding) for q in eb] for p in ea]
        khop = max(min(m[0][0], m[1][1]), min(m[0][1], m[1][0]))
        chung = {e.id for e in ea} & {e.id for e in eb}
        if khop >= trung or (chung and khop >= nguong):
            cha[goc(i)] = goc(j)
        elif chung_trich_dan and x.loai == y.loai and (
            {_khoa_trich(e) for e in ea} & {_khoa_trich(e) for e in eb}
        ):
            cha[goc(i)] = goc(j)
    dai_dien: dict[int, str] = {}
    for i, c in enumerate(conflicts):
        dai_dien.setdefault(goc(i), c.id)
        c.nhom = dai_dien[goc(i)]
    return len(dai_dien)
