"""Kiểm báo cáo BẰNG MÁY, sau khi soạn xong.

Ba phép kiểm, tất cả đều cơ học — không cần nhãn tay, nên chạy được trên mọi
lần chạy và báo cáo được thành số liệu:

* **Tồn tại** (*existence*): mọi ``evidence_ids`` trong báo cáo phải trỏ tới
  bằng chứng có thật trong bundle.
* **Có trích dẫn**: câu nào không mang id nào thì bị đếm — văn không nguồn là
  thứ duy nhất trong báo cáo này không kiểm được.
* **Trung thực số liệu** (*fidelity*, phần kiểm được bằng máy): mọi con số
  xuất hiện trong câu phải xuất hiện trong ít nhất một trích dẫn mà chính câu
  đó viện dẫn. Đây là chỗ mô hình sai nhiều nhất và cũng là chỗ người đọc tin
  nhất.

Cái KHÔNG kiểm ở đây, và không được nói là đã kiểm: câu có thực sự được trích
dẫn ủng hộ về mặt ngữ nghĩa hay không (*applicability*). Phép đó cần người
chấm trên mẫu, hoặc một mô hình chấm riêng; bộ này chỉ nói "không phát hiện
sai lệch cơ học", không nói "đúng".

Con số do bộ này trả về là số liệu mô tả chất lượng đầu ra, không phải nhãn
vàng: nó đo mã sinh báo cáo, không đo thế giới.
"""
from __future__ import annotations

from typing import Optional

import re
from typing import Iterable

from ..models.schemas import CitedStatement, KetQuaKiemTra, LoiKiemTra
from .bundle import EvidenceBundle
from .sections import BaoCaoTheoMuc

_SO = re.compile(r"\d[\d.,]*")


def _chuan_hoa_so(tho: str) -> set[str]:
    """Trả về CÁC dạng chuẩn hoá có thể của một chuỗi số.

    Tiếng Việt dùng dấu phẩy thập phân và dấu chấm hàng nghìn, nhưng nguồn
    dịch máy và nguồn tiếng Anh thì ngược lại; ``1.200`` có thể là "một nghìn
    hai trăm" hoặc "1,2". Sinh cả hai cách đọc rồi so khớp bất kỳ — bộ kiểm
    này chỉ được phép kêu khi chắc chắn có lệch, vì mỗi báo động giả sẽ khiến
    người dùng bỏ qua cả những báo động thật.
    """
    tho = tho.strip().strip(".,")
    if not tho:
        return set()
    dang: set[str] = set()
    for thap_phan, hang_nghin in ((",", "."), (".", ",")):
        s = tho.replace(hang_nghin, "")
        if s.count(thap_phan) > 1:
            continue
        s = s.replace(thap_phan, ".")
        try:
            gia_tri = float(s)
        except ValueError:
            continue
        # bỏ số 0 thừa sau dấu thập phân: "8,10" và "8.1" là một
        dang.add(f"{gia_tri:.10g}")
    return dang


def _cac_so(van_ban: str, *, bo_ten: bool = True) -> list[tuple[str, set[str]]]:
    """Các con số trong văn bản, kèm dạng chuẩn hoá.

    Ngày tháng dạng ``3/7/2026`` được tách thành từng số con để so khớp với
    trích dẫn viết ``ngày 3 tháng 7 năm 2026``.
    """
    ket: list[tuple[str, set[str]]] = []
    van_ban = van_ban.translate(_CHI_SO)
    for m in _SO.finditer(van_ban):
        # Chữ số dính liền sau một chữ cái là một phần của TÊN, không phải số
        # lượng: CO2, CH4, PM2.5, G20, COP28. Câu viết "tấn CO2" từ trích dẫn
        # "carbon dioxide" không có gì sai về số liệu (báo động giả 17/10/2026).
        # Chỉ bỏ ở phía CÂU (bo_ten=True). Phía trích dẫn giữ hết: "USD20" là
        # số tiền thật, và kho số của trích dẫn càng rộng thì càng ít báo giả.
        if bo_ten and m.start() > 0 and van_ban[m.start() - 1].isalpha():
            continue
        tho = m.group(0).rstrip(".,")
        dang = _chuan_hoa_so(tho)
        if dang:
            ket.append((tho, dang))
    return ket


# Chữ số chỉ số dưới/trên (CO₂, m²): đổi về chữ số thường ở CẢ câu lẫn trích
# dẫn. Không đổi thì "CO2" trong câu bị báo là số "2" không có trong trích dẫn
# "CO₂" — báo động giả gặp thật 2/7 cờ ngày 17/10/2026.
_CHI_SO = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹", "01234567890123456789")

# Tên tháng tiếng Anh → số tháng. Câu tiếng Việt viết "tháng 10/2023" từ trích
# dẫn "October 2023": số 10 có trong trích dẫn, chỉ là viết bằng chữ — 3/7 cờ
# ngày 17/10/2026 là trường hợp này. Chỉ thêm số tháng vào KHO SỐ của trích
# dẫn (phía được so), không đổi gì ở phía câu.
_THANG = {
    ten: i
    for i, ds in enumerate(
        [
            ("january", "jan"), ("february", "feb"), ("march", "mar"), ("april", "apr"),
            ("may",), ("june", "jun"), ("july", "jul"), ("august", "aug"),
            ("september", "sep", "sept"), ("october", "oct"), ("november", "nov"),
            ("december", "dec"),
        ],
        start=1,
    )
    for ten in ds
}
_TEN_THANG = re.compile(r"\b(" + "|".join(sorted(_THANG, key=len, reverse=True)) + r")\b\.?", re.I)
# "may" là động từ thường gặp: chỉ tính khi đứng cạnh số (May 2025, 5 May).
_MAY_CANH_SO = re.compile(r"(\d\s*May\b|\bMay\s*\d)")


def _so_thang_trong(van_ban: str) -> set[str]:
    ra: set[str] = set()
    for m in _TEN_THANG.finditer(van_ban):
        ten = m.group(1).lower()
        if ten == "may" and not _MAY_CANH_SO.search(van_ban[max(0, m.start() - 4): m.end() + 6]):
            continue
        ra.add(f"{float(_THANG[ten]):.10g}")
    return ra


# "điểm 7,8" trong trích dẫn được câu viết lại thành "điểm 7, 8" (hai giá trị,
# XH-05 ghi50) — dấu phẩy kiểu Việt vừa là thập phân vừa là liệt kê. Chỉ tách
# khi phần sau dấu phẩy có ĐÚNG một chữ số và không kèm %, để "8,18%" vẫn là
# một số.
_PHAY_MOT_SO = re.compile(r"(?<![\d.,])(\d{1,3}),(\d)(?![\d%])")


# Số viết bằng chữ tiếng Anh trong trích dẫn ("nine-day", "five-year",
# "fourth quarter", "eight crimes"): câu tiếng Việt viết lại bằng chữ số. Kiểm
# tay 27 cờ "số không có trong trích dẫn" của phat_lai50 (13/11/2026): 5 cờ là
# trường hợp này. Như tên tháng: chỉ thêm vào KHO SỐ của trích dẫn.
_SO_CHU = {
    ten: i
    for i, ds in enumerate(
        [
            ("zero",), ("one", "first", "single"), ("two", "second", "twice", "double"),
            ("three", "third", "triple"), ("four", "fourth", "quarter"), ("five", "fifth"),
            ("six", "sixth"), ("seven", "seventh"), ("eight", "eighth"), ("nine", "ninth"),
            ("ten", "tenth"), ("eleven", "eleventh"), ("twelve", "twelfth"),
        ]
    )
    for ten in ds
}
_SO_CHU.pop("quarter")  # "quarter" ≠ 4; "fourth quarter" đã có "fourth"
_SO_CHU.update({"thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
                "eighteen": 18, "nineteen": 19, "twenty": 20, "thirty": 30, "forty": 40,
                "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90, "hundred": 100})
_TEN_SO_CHU = re.compile(r"\b(" + "|".join(sorted(_SO_CHU, key=len, reverse=True)) + r")\b", re.I)


def _so_bang_chu_trong(van_ban: str) -> set[str]:
    return {f"{float(_SO_CHU[m.group(1).lower()]):.10g}" for m in _TEN_SO_CHU.finditer(van_ban)}


def _kho_so_cua_trich_dan(quotes: Iterable[str]) -> set[str]:
    kho: set[str] = set()
    for q in quotes:
        q = q.translate(_CHI_SO)
        for _, dang in _cac_so(q, bo_ten=False):
            kho |= dang
        kho |= _so_thang_trong(q)
        kho |= _so_bang_chu_trong(q)
        for m in _PHAY_MOT_SO.finditer(q):
            for x in m.groups():
                kho |= {f"{float(x):.10g}"}
    return kho


def kiem_tra(
    bao_cao: BaoCaoTheoMuc,
    bundle: EvidenceBundle,
    *,
    kiem_tom_tat: bool = True,
    cau_hoi: Optional[str] = None,
    tieu_de_nguon: bool = False,
) -> KetQuaKiemTra:
    """Đối chiếu báo cáo theo mục với bundle đã sinh ra nó.

    ``cau_hoi``: câu hỏi gốc. Số không có trong trích dẫn nhưng CÓ trong câu
    hỏi (năm, số hiệu luật người dùng đã nêu) được tách thành cờ nhẹ
    ``so_tu_cau_hoi`` thay vì ``so_khong_co_trong_trich_dan``: đúng sự thật do
    người dùng cung cấp, nhưng vẫn ghi lại vì câu không còn bám trích dẫn
    tuyệt đối. Không truyền thì hành vi như cũ.

    ``tieu_de_nguon`` (10/11/2026): số không có trong trích dẫn nhưng CÓ trong
    TIÊU ĐỀ của nguồn được trích ("Nghị quyết 172/2024/QH15 về…") thành cờ nhẹ
    ``so_tu_tieu_de``. Đợt ghi50: 47/82 câu lệch số thuộc loại này — tiêu đề
    được in cạnh trích dẫn trong ngữ cảnh, và người đọc thấy nó ở phần nguồn.
    """
    ket = KetQuaKiemTra()
    evidence_by_id = bundle.bang_chung_theo_id()
    tieu_de_theo_nguon = {s.id: (s.title or "") for s in getattr(bundle, "sources", []) or []}
    kho_hoi: set[str] = set()
    for _, dang in _cac_so(cau_hoi or "", bo_ten=False):
        kho_hoi |= dang

    for muc in bao_cao.muc:
        for cau in muc.cau:
            ket.so_cau += 1
            _kiem_mot_cau(cau, muc.sub_query_id, evidence_by_id, ket, kho_hoi,
                          tieu_de_theo_nguon if tieu_de_nguon else None)

    if kiem_tom_tat and bao_cao.summary_vi:
        _kiem_tom_tat(bao_cao, ket, kho_hoi)
    return ket


def _tach_lech(lech: list[tuple[str, set[str]]], kho_hoi: set[str]) -> tuple[list[str], list[str]]:
    """(số không có nguồn, số chỉ có trong câu hỏi)."""
    that = [tho for tho, dang in lech if not (dang & kho_hoi)]
    hoi = [tho for tho, dang in lech if dang & kho_hoi]
    return that, hoi


def _kiem_mot_cau(
    cau: CitedStatement,
    sub_query_id: str,
    evidence_by_id: dict,
    ket: KetQuaKiemTra,
    kho_hoi: Optional[set[str]] = None,
    tieu_de_theo_nguon: Optional[dict[str, str]] = None,
) -> None:
    trich = cau.text_vi[:90]
    tieu_de: list[str] = []
    if not cau.evidence_ids:
        ket.so_cau_khong_trich_dan += 1
        ket.loi.append(
            LoiKiemTra(
                loai="cau_khong_trich_dan",
                sub_query_id=sub_query_id,
                trich_cau=trich,
            )
        )
        return

    quotes: list[str] = []
    for eid in cau.evidence_ids:
        e = evidence_by_id.get(eid)
        if e is None:
            ket.so_id_khong_ton_tai += 1
            ket.loi.append(
                LoiKiemTra(
                    loai="id_khong_ton_tai",
                    sub_query_id=sub_query_id,
                    trich_cau=trich,
                    chi_tiet=eid,
                )
            )
            continue
        quotes.append(e.quote)
        if tieu_de_theo_nguon is not None:
            tieu_de.append(tieu_de_theo_nguon.get(e.source_id, ""))

    kho = _kho_so_cua_trich_dan(quotes)
    lech: list[tuple[str, set[str]]] = []
    for tho, dang in _cac_so(cau.text_vi):
        ket.so_so_lieu_kiem += 1
        if not (dang & kho):
            lech.append((tho, dang))
    that, hoi = _tach_lech(lech, kho_hoi or set())
    tu_tieu_de: list[str] = []
    if that and tieu_de:
        kho_td = _kho_so_cua_trich_dan(tieu_de)
        dang_cua = dict(lech)
        tu_tieu_de = [t for t in that if dang_cua.get(t, set()) & kho_td]
        that = [t for t in that if t not in tu_tieu_de]
    if tu_tieu_de:
        if not that:
            ket.so_cau_co_so_tu_tieu_de += 1
        ket.loi.append(
            LoiKiemTra(
                loai="so_tu_tieu_de",
                sub_query_id=sub_query_id,
                trich_cau=trich,
                chi_tiet=", ".join(tu_tieu_de),
            )
        )
    if that:
        ket.so_cau_co_so_lieu_lech += 1
        ket.loi.append(
            LoiKiemTra(
                loai="so_khong_co_trong_trich_dan",
                sub_query_id=sub_query_id,
                trich_cau=trich,
                chi_tiet=", ".join(that),
            )
        )
    elif hoi:
        ket.so_cau_co_so_tu_cau_hoi += 1
    if hoi:
        ket.loi.append(
            LoiKiemTra(
                loai="so_tu_cau_hoi",
                sub_query_id=sub_query_id,
                trich_cau=trich,
                chi_tiet=", ".join(hoi),
            )
        )


def _kiem_tom_tat(bao_cao: BaoCaoTheoMuc, ket: KetQuaKiemTra, kho_hoi: Optional[set[str]] = None) -> None:
    """Tóm tắt không được mang con số nào chưa mục nào nói.

    Cùng một luật, chỉ đổi kho đối chiếu: với tóm tắt thì "nguồn" của nó là
    các câu trong thân bài, không phải trích dẫn gốc.
    """
    kho: set[str] = set()
    for cau in bao_cao.tat_ca_cau():
        for _, dang in _cac_so(cau.text_vi):
            kho |= dang
    lech2 = [(tho, dang) for tho, dang in _cac_so(bao_cao.summary_vi) if not (dang & kho)]
    for _ in lech2:
        ket.so_so_lieu_kiem += 1
    lech, hoi = _tach_lech(lech2, kho_hoi or set())
    if hoi:
        ket.loi.append(
            LoiKiemTra(
                loai="so_tu_cau_hoi",
                sub_query_id="",
                trich_cau=bao_cao.summary_vi[:90],
                chi_tiet="tóm tắt: " + ", ".join(hoi),
            )
        )
    if lech:
        ket.loi.append(
            LoiKiemTra(
                loai="so_khong_co_trong_trich_dan",
                sub_query_id="",
                trich_cau=bao_cao.summary_vi[:90],
                chi_tiet="tóm tắt: " + ", ".join(lech),
            )
        )


def dong_tom_tat(ket: KetQuaKiemTra) -> str:
    """Một dòng để in ra CLI/log — dùng trong mục phương pháp của báo cáo."""
    return (
        f"Kiểm cơ học: {ket.so_cau} câu, "
        f"{ket.so_cau_khong_trich_dan} câu không trích dẫn, "
        f"{ket.so_id_khong_ton_tai} id không tồn tại, "
        f"{ket.so_cau_co_so_lieu_lech} câu có số không thấy trong trích dẫn, "
        f"{ket.so_cau_co_so_tu_cau_hoi} câu chỉ dùng thêm số từ câu hỏi "
        f"(trên {ket.so_so_lieu_kiem} con số)."
    )


def bo_sung_ben_kia_bat_dong(
    cac_cau: Iterable[CitedStatement],
    conflicts: Iterable,
    evidence_by_id: dict,
    url_cua_nguon: Optional[dict[str, str]] = None,
) -> int:
    """Câu thuật lại bất đồng nhưng chỉ trích MỘT bên → thêm trích dẫn bên kia.

    Đánh giá phat_lai50 (14/11/2026): 11/27 câu bị cờ "số không có trong trích
    dẫn" là câu kiểu "nguồn A nói X, nguồn B nói Y" mà chỉ trích bằng chứng của
    A; Y lấy từ mô tả bất đồng. Quy tắc (tất định, chỉ THÊM, không sửa chữ):
    với mỗi bất đồng có đúng một bên nằm trong ``evidence_ids`` của câu, nếu câu
    chứa con số không có trong trích dẫn đã nêu nhưng CÓ trong trích dẫn bên
    kia thì thêm id bên kia (và URL nguồn của nó). Trả số câu được bổ sung.
    """
    url_cua_nguon = url_cua_nguon or {}
    conflicts = list(conflicts)
    so_cau = 0
    for cau in cac_cau:
        ids = list(cau.evidence_ids or [])
        if not ids or not conflicts:
            continue
        kho = _kho_so_cua_trich_dan([evidence_by_id[i].quote for i in ids if i in evidence_by_id])
        thieu = [d for _, d in _cac_so(cau.text_vi or "") if not (d & kho)]
        if not thieu:
            continue
        them: list[str] = []
        for c in conflicts:
            a, b = c.evidence_id_a, c.evidence_id_b
            if (a in ids) == (b in ids):
                continue
            kia = b if a in ids else a
            e = evidence_by_id.get(kia)
            if e is None or kia in them:
                continue
            kho_kia = _kho_so_cua_trich_dan([e.quote])
            if any(d & kho_kia for d in thieu):
                them.append(kia)
        if them:
            cau.evidence_ids = ids + them
            urls = list(cau.source_urls or [])
            for i in them:
                u = url_cua_nguon.get(evidence_by_id[i].source_id)
                if u and u not in urls:
                    urls.append(u)
            cau.source_urls = urls
            so_cau += 1
    return so_cau

