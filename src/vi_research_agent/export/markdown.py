"""Xuất ``BilingualReport`` ra Markdown đọc được và CSV chỉ số.

Đây là chỗ duy nhất biến kết quả pipeline thành thứ người đọc được: trước đây
CLI chỉ in ``model_dump`` JSON ra stdout, còn ``runs/*.json`` là log tái lập
chứ không phải báo cáo.

Ba nguyên tắc, vì báo cáo này là đầu ra được chấm trong luận văn:

1. **Không chữ nào không có nguồn.** Mỗi câu mang số trích dẫn ``[n]`` trỏ tới
   mục trong danh sách nguồn cuối bài. Số được gán theo thứ tự xuất hiện nên
   ổn định giữa hai lần chạy cùng dữ liệu.
2. **EEC/IR đứng cạnh chính câu mà nó nói về**, nhờ ``CitedStatement.claim_id``.
   Bảng chỉ số rời ở cuối vẫn giữ, nhưng người đọc không phải tự nối.
3. **Số nào cũng kiểm lại được.** Phần phụ lục in phân rã cụm phụ thuộc
   (kích thước từng cụm + w̄) để người đọc tính lại EEC bằng tay theo công
   thức trong PLAN.md §4 mà không cần mở log JSON.

Module không gọi LLM và không chạm mạng — chỉ định dạng dữ liệu đã có, nên
test được bằng object dựng tay.
"""

from __future__ import annotations

import csv
import io
from collections import Counter
from collections import defaultdict
from typing import Iterable, Optional

from ..config import ReportConfig
from ..models.schemas import (
    ResearchPlan,
    SourceTrustProfile,
    BilingualReport,
    DependencyEdge,
    CitedStatement,
    EvidenceMetrics,
    ExtractedEvidence,
    Source,
    SourceType,
)

_NHAN_LOAI_BAT_DONG = {
    "so_lieu": "số liệu lệch nhau",
    "ket_luan": "kết luận ngược nhau",
    "thoi_diem": "mốc thời gian khác nhau",
    "cap_nhat": "thông tin đã cập nhật",
}

EEC_CANH_BAO = 3.0  # = k của đề cương; phải khớp ReportConfig.eec_warning_threshold
"""Ngưỡng mặc định, giữ lại để mã gọi cũ và test không phải truyền tham số.
Nguồn sự thật khi chạy thật là ``ReportConfig.eec_warning_threshold``."""
"""Ngưỡng EEC để đánh dấu nhận định "chưa đủ nguồn độc lập".

EEC < 2 nghĩa là sau khi trừ phần phụ thuộc, nhận định thực tế dựa trên **chưa
tới hai** nguồn độc lập — dù đếm thô có thể ra 5, 6 nguồn. Đây là ranh giới có
ý nghĩa chứ không phải số tròn cho đẹp: dưới 2 thì không còn chỗ cho khái niệm
"được xác nhận bởi nguồn khác", vốn là mục đích của EEC.

Ngưỡng in thẳng vào phần chú giải của báo cáo để người đọc tự đổi nếu muốn.
"""


def _cau_do_tin_cay(
    m: Optional[EvidenceMetrics],
    *,
    nguong: float = EEC_CANH_BAO,
    kieu: str = "cu",
    so_nguon_cau: Optional[int] = None,
) -> str:
    """Nói EEC/IR bằng tiếng Việt thường, không ký hiệu.

    Người dùng trợ lý nghiên cứu cần biết "mấy nguồn này có độc lập không",
    không cần biết công thức. Ký hiệu `n`/`EEC`/`IR` vẫn còn nguyên trong
    phụ lục và trong ``runs/*.json`` để dùng cho chương kết quả.
    """
    if m is None:
        return "_(chưa tính được độ độc lập cho nhận định này)_"
    if kieu == "ro_rang":
        return _cau_do_tin_cay_ro_rang(m, nguong=nguong, so_nguon_cau=so_nguon_cau)
    trung = m.raw_source_count - m.effective_evidence_count
    cau = (
        f"Độ tin cậy: {m.raw_source_count} nguồn, tương đương "
        f"{m.effective_evidence_count:.1f} nguồn độc lập"
    )
    if trung >= 0.05:
        cau += f" (khoảng {trung:.1f} nguồn trùng nội dung với nguồn khác)"
    if m.don_nguon_goc and m.raw_source_count >= 2:
        # Nói thẳng trường hợp dễ gây hiểu lầm nhất: nhiều link nhưng một gốc.
        cau += f" — ⚠ cả {m.raw_source_count} nguồn cùng dẫn về một nguồn gốc"
    elif m.effective_evidence_count < nguong:
        cau += f" — ⚠ dưới {nguong:g} nguồn độc lập, nên coi là chưa đủ xác nhận"
    return cau + "."



def _cau_do_tin_cay_ro_rang(m: EvidenceMetrics, *, nguong: float, so_nguon_cau: Optional[int]) -> str:
    """Bản 13/11/2026 (``report.cau_do_tin_cay: ro_rang``), sửa hai chỗ đọc sai
    trên phat_lai50:

    * Chỉ số là của NHẬN ĐỊNH, còn câu văn có thể chỉ trích một phần nguồn
      (mô hình tách một nhận định thành nhiều câu) — 311/1.233 câu in "7 nguồn"
      dưới một câu chỉ có 3 số trích dẫn. Nay ghi rõ "câu trên trích k".
    * ``don_nguon_goc`` (mọi nguồn nối thành MỘT thành phần phụ thuộc) đi cùng
      EEC 2,3 bị in thành "tương đương 2,3 nguồn độc lập — ⚠ cả 7 nguồn cùng
      dẫn về một nguồn gốc": hai vế nghe như mâu thuẫn. Thực ra EEC đo mức
      phụ thuộc MỘT PHẦN (Kish), còn thành phần liên thông chỉ nói các nguồn
      có liên hệ thành chuỗi. Nay chỉ nói "cùng một nguồn gốc" khi EEC ≈ 1.
    """
    n, eec = m.raw_source_count, m.effective_evidence_count
    cau = f"Độ tin cậy của nhận định: {n} nguồn"
    if so_nguon_cau is not None and 0 < so_nguon_cau < n:
        cau += f" (câu trên trích {so_nguon_cau})"
    if n >= 2 and m.don_nguon_goc and eec < 1.5:
        return cau + f" — ⚠ cả {n} nguồn cùng dẫn về một nguồn gốc, nên chỉ tương đương 1 nguồn độc lập."
    cau += f", tương đương {eec:.1f} nguồn độc lập"
    if n >= 2 and m.don_nguon_goc:
        cau += " — ⚠ các nguồn có liên hệ với nhau (đăng lại hoặc dẫn cùng một gốc)"
        if eec < nguong:
            cau += f"; chưa đủ {nguong:g} nguồn độc lập"
    elif eec < nguong:
        cau += f" — ⚠ dưới {nguong:g} nguồn độc lập, nên coi là chưa đủ xác nhận"
    return cau + "."

def _chu_thich_nguon(
    ho_so: Optional[SourceTrustProfile],
    so_nguon: dict[str, int],
    url_theo_source_id: dict[str, str],
) -> list[str]:
    """Các dòng chú thích tin cậy in ngay dưới một mục nguồn.

    Mỗi dòng ứng với một trường đã thu được, không có dòng nào là suy đoán.
    Thiếu thông tin thì nói thẳng là thiếu: nguồn không khai ngày công bố và
    nguồn chỉ có đoạn trích đều là điều người đọc cần biết để tự trừ hao.
    """
    if ho_so is None:
        return []
    # ⚠ cho mạng xã hội (search/loai_nguon.py): nhãn đã nói "không phải nguồn
    # uy tín", ký hiệu để mắt bắt được ngay khi lướt danh sách nguồn.
    phan = [("⚠ " if ho_so.phan_loai == "mang_xa_hoi" else "") + ho_so.nhan_phan_loai]
    phan.append(
        f"đăng {ho_so.ngay_cong_bo}" if ho_so.ngay_cong_bo else "không rõ ngày đăng"
    )
    phan.append(f"lấy qua {ho_so.lay_qua}")
    phan.append(
        "đã lấy được toàn văn"
        if ho_so.co_toan_van
        else "⚠ chỉ có đoạn trích, chưa đối chiếu được toàn văn"
    )
    # DOI đã in ở dòng mô tả nguồn phía trên, không lặp lại.
    # Dùng bullet con thay vì thụt lề trần: dòng thụt 3 space bị Markdown nối
    # tiếp vào đoạn văn của mục cha, ba dòng chú thích sẽ dính thành một khối.
    dong = ["   - " + " · ".join(phan)]

    so_trung = sorted(
        {
            so_nguon[u]
            for sid in ho_so.trung_voi_source_ids
            if (u := url_theo_source_id.get(sid)) in so_nguon
        }
    )
    if so_trung:
        ds = ", ".join(f"[{n}]" for n in so_trung)
        dong.append(
            f"   - Trùng nội dung với {ds} — nhóm này tính là một xác nhận, "
            "không phải nhiều."
        )
    return dong


def _nhan_chi_so(m: Optional[EvidenceMetrics], *, nguong: float = EEC_CANH_BAO) -> str:
    if m is None:
        return "_(chưa tính chỉ số cho nhận định này)_"
    canh_bao = (
        f" — ⚠ EEC < {nguong:g}: chưa tới {nguong:g} nguồn độc lập"
        if m.effective_evidence_count < nguong
        else ""
    )
    return (
        f"`n={m.raw_source_count}` · "
        f"`EEC={m.effective_evidence_count:.2f}` · "
        f"`EIR={m.independence_ratio:.2f}`{canh_bao}"
    )


def _danh_so_nguon(statements: Iterable[CitedStatement]) -> dict[str, int]:
    """URL -> số trích dẫn, theo thứ tự xuất hiện trong báo cáo.

    Theo thứ tự xuất hiện (không phải theo bảng chữ cái) để số trích dẫn khớp
    với thứ tự người đọc gặp chúng, và ổn định giữa các lần chạy cùng dữ liệu.
    """
    so: dict[str, int] = {}
    for st in statements:
        for url in st.source_urls:
            if url not in so:
                so[url] = len(so) + 1
    return so


NOI_CUNG_CUM = "≡"
"""Ký hiệu nối các số trích dẫn thuộc cùng một cụm phụ thuộc.

Không có ký hiệu này thì phần trích dẫn tự phản bác chỉ số ngay bên dưới nó:
một câu mang ``[1][2][3][4]`` trông như bốn xác nhận độc lập, trong khi
``EEC=2.00`` nói rằng thực chất chỉ có hai. Ba nguồn đăng lại cùng một bài
phải hiện ra là **một** bằng chứng hữu hiệu ngay trong dòng trích dẫn, chứ
không chỉ trong một con số mà người đọc phải tự đối chiếu.
"""


def _trich_dan(
    st: CitedStatement,
    so_nguon: dict[str, int],
    m: Optional[EvidenceMetrics] = None,
    url_theo_evidence: Optional[dict[str, str]] = None,
) -> str:
    """Số trích dẫn của một câu, nhóm theo cụm phụ thuộc nếu biết cụm.

    Thiếu ``m``/``url_theo_evidence`` (ví dụ đọc lại log cũ không còn danh sách
    bằng chứng) thì lùi về dạng phẳng ``[1][2]`` — mất phần nhóm, không mất
    trích dẫn.
    """
    so_cua_url = {u: so_nguon[u] for u in st.source_urls if u in so_nguon}
    if not m or not m.clusters or not url_theo_evidence:
        return "".join(f"[{n}]" for n in sorted(so_cua_url.values()))

    con_lai = dict(so_cua_url)
    nhom: list[list[int]] = []
    for cum in m.clusters:
        trong_cum = sorted(
            {
                con_lai.pop(url)
                for eid in cum.evidence_ids
                if (url := url_theo_evidence.get(eid)) in con_lai
            }
        )
        if trong_cum:
            nhom.append(trong_cum)
    # URL không thuộc cụm nào (không nên xảy ra, nhưng không được mất trích dẫn).
    nhom += [[n] for n in sorted(con_lai.values())]
    nhom.sort(key=lambda g: g[0])
    return "".join("[" + NOI_CUNG_CUM.join(str(n) for n in g) + "]" for g in nhom)


def _mo_ta_nguon(url: str, src: Optional[Source], gon: bool = False) -> str:
    """Một dòng mô tả nguồn trong mục "Nguồn" cuối báo cáo.

    ``gon=True`` bỏ phần metadata trong ngoặc: khi nguồn đã có khối chú thích
    tin cậy in ngay dưới, in lại domain/ngày/đường lấy ở đây là lặp — người
    đọc phải đọc hai lần cùng một thứ để nhận ra chúng giống nhau.

    Nguồn học thuật in thêm **tên tạp chí/hội nghị và DOI**, và DOI đứng
    trước URL: URL trang đích của nhà xuất bản đổi theo hệ thống của họ, còn
    DOI là định danh bền — người chấm tra lại bài sau một năm thì tra bằng
    DOI. Không in hai thứ này thì một bài bình duyệt hiện ra y hệt một trang
    tin, tức là phần bằng chứng mạnh nhất của báo cáo *trông* yếu đúng bằng
    phần yếu nhất.
    """
    if src is None:
        # Không có Source (ví dụ đọc lại log cũ chỉ còn URL) — vẫn phải in ra
        # được, không bỏ mục trích dẫn.
        return f"<{url}>"
    phan = [f"**{src.title}**" if src.title else "(không có tiêu đề)"]
    la_hoc_thuat = src.source_type is SourceType.SCHOLARLY
    if la_hoc_thuat:
        if src.venue:
            phan.append(f"*{src.venue}*")
        if src.doi:
            phan.append(f"doi:{src.doi}")
    phan.append(f"<{url}>")
    if gon:
        return " · ".join(phan)

    meta: list[str] = []
    if la_hoc_thuat:
        # Nhãn loại nguồn chỉ in cho nguồn học thuật: web là mặc định, in
        # "web" lên mọi dòng còn lại là nhiễu chứ không phải thông tin.
        meta.append("học thuật")
    meta += [p for p in (src.domain, src.language.value) if p]
    if src.published_at is not None:
        meta.append(f"xuất bản {src.published_at:%Y-%m-%d}")
    meta.append(f"lấy qua {src.retrieved_via}")
    return " · ".join(phan) + f" ({', '.join(meta)})"


def _nhom_theo_nhanh(
    report: BilingualReport, plan: Optional[ResearchPlan]
) -> list[tuple[Optional[str], list[CitedStatement]]]:
    """Gom các câu theo truy vấn con, giữ thứ tự ưu tiên của kế hoạch.

    Trả về ``[(tiêu đề mục | None, [câu...])]``. Tiêu đề ``None`` nghĩa là in
    phẳng như trước: các log lần chạy cũ (``runs/*.json``) không có
    ``sub_query_id`` trên câu, và ép chúng vào một mục đặt tên tuỳ tiện là
    nói với người đọc một cấu trúc mà dữ liệu không có.
    """
    co_nhanh = {st.sub_query_id for st in report.statements if st.sub_query_id}
    if not co_nhanh or plan is None:
        return [(None, list(report.statements))]

    theo_nhanh: dict[str, list[CitedStatement]] = defaultdict(list)
    for st in report.statements:
        theo_nhanh[st.sub_query_id].append(st)

    ra: list[tuple[Optional[str], list[CitedStatement]]] = []
    for sq in sorted(plan.sub_queries, key=lambda q: (q.priority, q.text)):
        if theo_nhanh.get(sq.id):
            ra.append(((getattr(report, "tieu_de_muc", None) or {}).get(sq.id) or sq.text, theo_nhanh.pop(sq.id)))
    con_lai = [st for nhom in theo_nhanh.values() for st in nhom]
    if con_lai:
        # Câu không thuộc nhánh nào của kế hoạch. Phải trùng nhãn với
        # ChatPane.tsx::nhomTheoNhanh và report/sections.py::TIEU_DE_NGOAI_NHANH.
        ra.append(("Thông tin liên quan khác", con_lai))
    return ra


def _khoi_bat_dong(
    report: BilingualReport,
    quote_theo_evidence: dict[str, str],
    so_nguon: dict[str, int],
    tach_muc_cap_nhat: Optional[bool] = None,
) -> list[str]:
    """Mục "các điểm nguồn không thống nhất".

    In cả hai phía kèm trích dẫn nguyên văn, không kết luận bên nào đúng:
    phán xử đó cần kiến thức ngoài bằng chứng đã thu, còn việc *có tranh
    cãi* thì tự nó đã là kết quả nghiên cứu đáng báo cáo — và là thứ chỉ số
    độc lập không đo được, vì EEC chỉ phạt phần các nguồn trùng nhau.
    """
    loi = getattr(report, "loi_kiem_bat_dong", None)
    if loi and not report.conflicts:
        # Chưa kiểm ≠ không có: không in im lặng như thể nguồn thống nhất.
        return ["## Các điểm nguồn không thống nhất", "",
                "_Chưa kiểm được bất đồng giữa các nguồn trong lần chạy này "
                "(bước phát hiện bất đồng bị lỗi). Không có mục nào dưới đây "
                "không có nghĩa là các nguồn thống nhất._", ""]
    if not report.conflicts:
        return []

    def _hai_ben(c, d):
        """In các trích dẫn của MỘT nhóm chủ đề (``c`` là danh sách cặp cùng
        ``nhom``); mỗi trích dẫn chỉ in một lần."""
        da_in: set = set()
        for x in c:
            for ben, ev_id, url in (("a", x.evidence_id_a, x.source_url_a), ("b", x.evidence_id_b, x.source_url_b)):
                quote = quote_theo_evidence.get(ev_id, "")
                khoa = (url, quote.strip().lower()) if quote else ev_id
                if ev_id in da_in or khoa in da_in:
                    continue
                da_in |= {ev_id, khoa}
                so = so_nguon.get(url)
                nhan = f"[{so}]" if so else (url or "nguồn không rõ")
                if x.loai == "cap_nhat" and getattr(x, "ben_moi_hon", None):
                    nhan += " (mới hơn)" if ben == x.ben_moi_hon else " (cũ hơn)"
                d.append(f"  - {nhan}: {quote}" if quote else f"  - {nhan}")
        d.append("")

    def _theo_nhom(ds):
        # Cặp cùng ``nhom`` (gan_nhom_chu_de) in thành một mục; không có nhóm
        # thì mỗi cặp một mục như cũ.
        nhom: dict = {}
        for x in ds:
            nhom.setdefault(getattr(x, "nhom", None) or x.id, []).append(x)
        return list(nhom.values())

    # Từ 10/11/2026 "cap_nhat" (thông tin đã thay đổi theo thời gian) in ở mục
    # RIÊNG: gọi nó là "nguồn không thống nhất" là sai cho khoảng 1/3 số cặp
    # của đợt ghi50 (dự báo cũ vs mới, dự kiến vs chính thức).
    tach = tach_muc_cap_nhat if tach_muc_cap_nhat is not None else (getattr(report, "tach_muc_cap_nhat", None) is not False)
    if tach:
        mau_thuan = [c for c in report.conflicts if c.loai != "cap_nhat"]
        cap_nhat = [c for c in report.conflicts if c.loai == "cap_nhat"]
    else:
        # 15/11/2026: gộp một mục; cặp "cap_nhat" vẫn ghi loại + (mới hơn/cũ hơn).
        mau_thuan, cap_nhat = list(report.conflicts), []
    d: list[str] = []
    if mau_thuan:
        d += ["## Các điểm nguồn không thống nhất", ""]
        for g in _theo_nhom(mau_thuan):
            c = g[0]
            them = f" _({len(g)} cặp nguồn)_" if len(g) > 1 else ""
            d.append(f"- **{_NHAN_LOAI_BAT_DONG.get(c.loai, c.loai or 'khác')}** — {c.mo_ta}{them}")
            _hai_ben(g, d)
    if cap_nhat:
        d += ["## Thông tin đã thay đổi theo thời gian", "",
              "_Các nguồn dưới đây khác nhau vì một bên là thông tin cũ hơn (dự kiến, "
              "dự thảo, dự báo trước đó). Nên dùng thông tin mới hơn và kiểm lại ngày._", ""]
        for g in _theo_nhom(cap_nhat):
            them = f" _({len(g)} cặp nguồn)_" if len(g) > 1 else ""
            d.append(f"- {g[0].mo_ta}{them}")
            _hai_ben(g, d)
    return d


def _khoi_khoang_trong(report: BilingualReport) -> list[str]:
    """Mục "chưa trả lời được" — nhánh kế hoạch không thu được nhận định nào.

    Đây là kết quả, không phải lỗi cần giấu: người đọc phân biệt được "đã
    tìm mà không có" với "không nghĩ tới", và biết chỗ nào cần tự tìm thêm.
    """
    if not report.unanswered_sub_queries:
        return []
    d = ["## Chưa trả lời được", ""]
    td = getattr(report, "tieu_de_muc", None) or {}
    khong_co = [g for g in report.unanswered_sub_queries if g.ly_do == "khong_co_bang_chung"]
    loi = [g for g in report.unanswered_sub_queries if g.ly_do != "khong_co_bang_chung"]
    if khong_co:
        d.append(
            "Các nhánh sau đã được lập kế hoạch và tìm kiếm nhưng không thu được "
            "bằng chứng nào đủ để đưa ra nhận định:"
        )
        d.append("")
        d += [f"- {td.get(g.sub_query_id) or g.text}" for g in khong_co]
        d.append("")
    if loi:
        # Tách riêng: nói "không có bằng chứng" về một nhánh có 22 nhận định
        # (lần chạy 17/10/2026) là báo sai kết quả nghiên cứu.
        d.append(
            "Các nhánh sau CÓ bằng chứng nhưng không soạn được thành mục "
            "(lỗi ở bước viết báo cáo, không phải thiếu nguồn) — chạy lại có "
            "thể khắc phục:"
        )
        d.append("")
        for g in loi:
            ly_do = "mô hình trả về định dạng hỏng" if g.ly_do == "loi_soan" else "mọi câu bị loại vì sai id bằng chứng"
            d.append(f"- {td.get(g.sub_query_id) or g.text} — {g.so_nhan_dinh} nhận định; {ly_do}")
        d.append("")
    return d


def to_markdown(
    report: BilingualReport,
    sources: Optional[Iterable[Source]] = None,
    config: Optional[ReportConfig] = None,
    evidence: Optional[Iterable[ExtractedEvidence]] = None,
    edges: Optional[Iterable[DependencyEdge]] = None,
    profiles: Optional[Iterable[SourceTrustProfile]] = None,
    plan: Optional[ResearchPlan] = None,
) -> str:
    """Kết xuất báo cáo Markdown.

    ``config`` quyết định phần nào được in: ``languages`` (bỏ ``en`` thì ra báo
    cáo một thứ tiếng), ``include_citations`` (số ``[n]`` sau mỗi câu),
    ``include_source_links`` (danh sách nguồn cuối bài). Ba khoá này trước đây
    có trong ``config/default.yaml`` nhưng không đường code nào đọc.
    """
    config = config or ReportConfig()
    nguong = config.eec_warning_threshold
    src_list = list(sources or [])
    src_by_url = {s.url: s for s in src_list}
    url_by_source_id = {s.id: s.url for s in src_list}
    quote_theo_evidence = {e.id: e.quote for e in (evidence or [])}
    url_theo_evidence = {
        e.id: url
        for e in (evidence or [])
        if (url := url_by_source_id.get(e.source_id)) is not None
    }
    metrics_by_claim = {m.claim_id: m for m in report.evidence_metrics}
    ho_so_theo_url = {h.url: h for h in (profiles or [])}
    edge_list = list(edges or [])
    so_nguon = _danh_so_nguon(report.statements) if config.include_citations else {}
    co_vi = "vi" in config.languages
    co_en = "en" in config.languages

    d: list[str] = [f"# {report.query}", ""]
    d.append(f"*Tạo lúc {report.generated_at:%Y-%m-%d %H:%M} UTC*")
    d.append("")

    if co_vi and report.summary_vi:
        d += ["## Tóm tắt", "", report.summary_vi, ""]
    if co_en and report.summary_en:
        d += ["## Summary", "", report.summary_en, ""]

    # Số thứ tự của nhận định đúng như sẽ in ở thân bài, để mục tổng thể gọi
    # được tên "#3" — cùng thứ tự với vòng lặp in bên dưới.
    so_thu_tu: dict[str, int] = {}
    _i = 0
    for _tieu_de, _nhom in _nhom_theo_nhanh(report, plan):
        for _st in _nhom:
            _i += 1
            if _st.claim_id:
                so_thu_tu.setdefault(_st.claim_id, _i)
    tong_ket = _tong_ket_canh_bao(report, nguong=nguong, so_thu_tu=so_thu_tu)
    if tong_ket:
        d += ["## Độ tin cậy tổng thể", "", tong_ket, ""]

    if not report.statements:
        # Đường "không tìm thấy bằng chứng" của bước 6 — vẫn phải ra tài liệu
        # hợp lệ, vì "không có bằng chứng" cũng là một kết quả cần báo cáo.
        d += [
            "## Nhận định",
            "",
            "_Không có nhận định nào được bằng chứng hỗ trợ._",
            "",
        ]
        d += _khoi_khoang_trong(report)
        return "\n".join(d) + "\n"

    d += ["## Nhận định và bằng chứng", ""]
    nhom_nhanh = _nhom_theo_nhanh(report, plan)
    # Mỗi câu vẫn đánh số liên tục qua các mục: số thứ tự là cách người đọc
    # và các mục sau (bất đồng, phụ lục) gọi tên một nhận định, nên nó phải
    # là một dãy duy nhất trong cả tài liệu.
    i = 0
    for tieu_de, nhom in nhom_nhanh:
        muc = "####" if tieu_de else "###"
        if tieu_de:
            d += [f"### {tieu_de}", ""]
        for st in nhom:
            i += 1
            m_st = metrics_by_claim.get(st.claim_id)
            dan = (
                _trich_dan(st, so_nguon, m_st, url_theo_evidence)
                if config.include_citations
                else ""
            )
            d.append(f"{muc} {i}. Nhận định")
            d.append("")
            if co_vi:
                d.append(f"{st.text_vi} {dan}".rstrip())
                d.append("")
            if co_en:
                d.append(f"*EN:* {st.text_en} {dan}".rstrip())
                d.append("")
            d.append(_cau_do_tin_cay(
                m_st, nguong=nguong, kieu=getattr(config, "cau_do_tin_cay", "cu"),
                so_nguon_cau=len({url_theo_evidence[e] for e in st.evidence_ids if url_theo_evidence.get(e)}) or None,
            ))
            d.append("")

    d += _khoi_bat_dong(report, quote_theo_evidence, so_nguon, getattr(config, "tach_muc_cap_nhat", None))
    d += _khoi_khoang_trong(report)
    d += _khoi_nhan_dinh_luoc(report, nguong)

    if config.include_source_links and so_nguon:
        d += ["## Nguồn", ""]
        for url, n in sorted(so_nguon.items(), key=lambda kv: kv[1]):
            ho_so = ho_so_theo_url.get(url)
            d.append(f"{n}. {_mo_ta_nguon(url, src_by_url.get(url), gon=ho_so is not None)}")
            # Chú thích tin cậy đi liền dưới từng nguồn, không gom thành mục
            # riêng: người đọc đang nhìn trích dẫn nào thì cần biết về đúng
            # nguồn đó, và gom lại thì phải tra ngược số hiệu.
            d += _chu_thich_nguon(ho_so, so_nguon, url_by_source_id)
        d.append("")

    # Phần phương pháp lùi xuống cuối, sau nội dung và sau danh sách nguồn.
    # Bài toán gốc là trợ lý nghiên cứu: người đọc phải gặp câu trả lời và
    # nguồn trước, chứ không phải gặp bảng chỉ số của luận văn trước. EEC/IR
    # vẫn tính đủ và vẫn in đủ — chỉ đổi chỗ, không cắt.
    d += ["## Phụ lục — cách đo độ độc lập của bằng chứng", ""]
    d += [
        "Phần này dành cho người muốn kiểm lại cách tính; phần trên đã nói "
        "cùng nội dung bằng lời thường.",
        "",
    ]
    if config.include_citations and url_theo_evidence:
        # Chỉ giải thích ký hiệu khi nó thật sự xuất hiện trong bài — đọc log
        # cũ không có danh sách bằng chứng thì trích dẫn in phẳng, giải thích
        # một ký hiệu không có mặt chỉ làm người đọc đi tìm.
        d += [
            f"Trong danh sách trích dẫn, các nguồn nối bằng `{NOI_CUNG_CUM}` thuộc "
            f"**cùng một cụm phụ thuộc**: cả cụm tính là MỘT bằng chứng hữu hiệu. "
            f"Ví dụ `[1{NOI_CUNG_CUM}2{NOI_CUNG_CUM}3][4]` = 4 nguồn nhưng chỉ 2 "
            "bằng chứng hữu hiệu.",
            "",
        ]
    d += _bang_chi_so(report)
    d += [
        "",
        "Chú giải: `n` = số bằng chứng thô; `EEC` = số bằng chứng hữu hiệu sau khi "
        "trừ phần phụ thuộc; `EIR` = EEC/n. "
        f"Nhận định có `EEC` < {nguong:g} bị đánh dấu ⚠ vì thực tế dựa trên "
        f"chưa tới {nguong:g} nguồn độc lập.",
        "",
    ]

    phu_luc = _phu_luc_cum(report, edge_list)
    if phu_luc:
        d += ["### Phân rã cụm phụ thuộc", ""]
        d += [
            "Để kiểm lại EEC bằng tay theo công thức trong PLAN.md §4: mỗi cụm là "
            "một thành phần liên thông của đồ thị phụ thuộc, `w̄` là trọng số phụ "
            "thuộc trung bình trong cụm.",
            "",
        ]
        d += phu_luc
        d.append("")

    if report.glossary_terms_used:
        d += [
            "## Thuật ngữ đã dùng",
            "",
            ", ".join(f"`{t}`" for t in report.glossary_terms_used),
            "",
        ]

    return "\n".join(d) + "\n"


def _bang_chi_so(report: BilingualReport, *, nguong: float = EEC_CANH_BAO) -> list[str]:
    dong = [
        "| nhận định | claim_id | n | EEC | EIR | EIR* | số nguồn gốc | công thức |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    thu_tu = {st.claim_id: i for i, st in enumerate(report.statements, 1)}

    def _o(x, fmt="{:.2f}"):
        return "—" if x is None else fmt.format(x)

    for m in report.evidence_metrics:
        canh_bao = " ⚠" if m.effective_evidence_count < nguong else ""
        stt = thu_tu.get(m.claim_id)
        dong.append(
            f"| {stt if stt else '—'} | `{m.claim_id[:8]}` | {m.raw_source_count} | "
            f"{m.effective_evidence_count:.2f}{canh_bao} | "
            f"{m.independence_ratio:.2f} | {_o(m.eir_chuan_hoa)} | "
            f"{_o(m.so_nguon_goc, '{}')} | `{m.formula}` |"
        )
    return dong


def _tong_ket_canh_bao(
    report: BilingualReport,
    *,
    nguong: float = EEC_CANH_BAO,
    so_thu_tu: Optional[dict[str, int]] = None,
) -> Optional[str]:
    """Mục "Độ tin cậy tổng thể": chia nhận định TRONG BÁO CÁO theo bậc xác nhận.

    Bản trước in một dòng "⚠ k/n nhận định dưới ngưỡng". Lần chạy 17/10/2026
    cho "⚠ 138/138": một cảnh báo áp cho mọi nhận định không giúp người đọc
    chọn được gì, và đọc lên như "cả báo cáo không đáng tin". Nay tách bốn bậc
    và chỉ ra các nhận định được xác nhận rộng nhất, để người đọc biết nên bắt
    đầu tin từ đâu và kiểm lại chỗ nào.

    Chỉ đếm nhận định CÓ MẶT trong báo cáo (khi câu mang ``claim_id``): báo cáo
    giới hạn số nhận định mỗi mục, đếm cả phần không in ra là nói về thứ người
    đọc không thấy. Log cũ không có ``claim_id`` thì đếm toàn bộ như trước.
    """
    if not report.evidence_metrics:
        return None
    theo_claim = {m.claim_id: m for m in report.evidence_metrics}
    trong_bao_cao = list(dict.fromkeys(st.claim_id for st in report.statements if st.claim_id in theo_claim))
    ms = [theo_claim[c] for c in trong_bao_cao] or list(report.evidence_metrics)
    tong_thu = len(report.evidence_metrics)

    doc_lap_du = [m for m in ms if m.effective_evidence_count >= nguong]
    doc_lap_hai = [m for m in ms if 1.5 <= m.effective_evidence_count < nguong]
    cung_goc = [m for m in ms if m.effective_evidence_count < 1.5 and m.raw_source_count >= 2]
    mot_nguon = [m for m in ms if m.effective_evidence_count < 1.5 and m.raw_source_count < 2]

    d: list[str] = []
    if trong_bao_cao and len(ms) < tong_thu:
        d.append(
            f"Báo cáo trình bày **{len(ms)}/{tong_thu} nhận định** thu được — mỗi mục "
            "ưu tiên các nhận định có nhiều nguồn độc lập nhất; phần còn lại vẫn có "
            "trong log lần chạy."
        )
        d.append("")
    d += [
        "| Mức xác nhận | Số nhận định |",
        "|---|---|",
        f"| Từ {nguong:g} nguồn độc lập trở lên | {len(doc_lap_du)} |",
        f"| Khoảng 2 nguồn độc lập (dưới {nguong:g}) | {len(doc_lap_hai)} |",
        "| Nhiều nguồn nhưng trùng nội dung / cùng một gốc | " f"{len(cung_goc)} |",
        f"| Chỉ một nguồn | {len(mot_nguon)} |",
        "",
    ]
    manh = sorted(
        (m for m in ms if m.effective_evidence_count >= 1.5),
        key=lambda m: -m.effective_evidence_count,
    )[:3]
    if manh:
        ten = [
            (f"#{so_thu_tu[m.claim_id]}" if so_thu_tu and m.claim_id in so_thu_tu else "một nhận định")
            + f" (≈{m.effective_evidence_count:.1f} nguồn độc lập)"
            for m in manh
        ]
        d.append("Được xác nhận rộng nhất: " + ", ".join(ten) + ".")
    else:
        d.append("⚠ Chưa nhận định nào có từ 2 nguồn độc lập trở lên.")
    if mot_nguon or cung_goc:
        d.append("")
        d.append(
            "\"Chỉ một nguồn\" không có nghĩa là sai — nghĩa là chưa có nguồn thứ "
            "hai độc lập xác nhận. Nên mở nguồn gốc kiểm lại trước khi trích dẫn tiếp."
        )
    return "\n".join(d)

def _dau_hieu_trong_cum(
    evidence_ids: list[str], edges: list[DependencyEdge]
) -> str:
    """Các loại tín hiệu đã nối cụm này lại, kèm số cạnh mỗi loại.

    Không có phần này thì phụ lục nói được cụm gồm 3 bằng chứng nhưng không
    nói vì sao chúng cùng cụm — mà đó chính là phần cần cho phân tích lỗi:
    một cụm do `common_source` nối là suy luận (cùng dẫn một văn bản gốc), yếu
    hơn một cụm do `verbatim` nối (trùng câu chữ).
    """
    trong = set(evidence_ids)
    dem: Counter[str] = Counter(
        e.signal.value
        for e in edges
        if e.source_a in trong and e.source_b in trong
    )
    if not dem:
        return ""
    return ", ".join(
        f"`{sig}`×{n}" if n > 1 else f"`{sig}`" for sig, n in dem.most_common()
    )


def _khoi_nhan_dinh_luoc(report: BilingualReport, nguong: float) -> list[str]:
    """Nhận định có bằng chứng nhưng không vào thân bài vì giới hạn số nhận
    định mỗi mục. Đề cương §5.6: không loại bỏ im lặng — in kèm EEC và link để
    người đọc tự kiểm."""
    ds = list(getattr(report, "nhan_dinh_luoc", None) or [])
    if not ds:
        return []
    d = [
        "## Nhận định khác chưa đưa vào thân bài",
        "",
        f"{len(ds)} nhận định dưới đây có bằng chứng nhưng không được viết thành "
        "câu trong báo cáo vì mỗi mục chỉ giữ các nhận định có nhiều nguồn độc "
        "lập nhất. Phần lớn chỉ dựa trên một nguồn gốc — đọc như manh mối cần "
        "kiểm thêm, không phải kết luận.",
        "",
    ]
    theo_muc: dict[str, list] = {}
    for n in ds:
        td = (getattr(report, "tieu_de_muc", None) or {}).get(n.sub_query_id or "")
        theo_muc.setdefault(td or n.tieu_de_muc or "Khác", []).append(n)
    for tieu_de, nhom in theo_muc.items():
        d += [f"**{tieu_de}**", ""]
        for n in nhom:
            eec = "chưa đo được" if n.eec is None else f"{n.eec:.1f}"
            canh_bao = " ⚠" if (n.eec is not None and n.eec < nguong) else ""
            link = ", ".join(f"[{i}]({u})" for i, u in enumerate(n.urls[:5], 1))
            them = f" (+{len(n.urls) - 5})" if len(n.urls) > 5 else ""
            d.append(f"- {n.text} — EEC {eec}{canh_bao}, {n.so_nguon} nguồn: {link}{them}")
        d.append("")
    return d


def _phu_luc_cum(
    report: BilingualReport, edges: Optional[list[DependencyEdge]] = None
) -> list[str]:
    thu_tu = {st.claim_id: i for i, st in enumerate(report.statements, 1)}
    ra: list[str] = []
    for m in report.evidence_metrics:
        if not m.clusters:
            continue
        stt = thu_tu.get(m.claim_id)
        ra.append(
            f"- Nhận định {stt if stt else '(không có trong báo cáo)'} "
            f"(`{m.claim_id[:8]}`), {len(m.clusters)} cụm / "
            f"{m.raw_source_count} bằng chứng:"
        )
        for c in m.clusters:
            dau_hieu = _dau_hieu_trong_cum(c.evidence_ids, edges) if edges else ""
            ra.append(
                f"  - {len(c.evidence_ids)} bằng chứng, w̄ = "
                f"{c.average_pairwise_weight:.2f}"
                + (
                    f", đại diện `{c.representative_evidence_id[:8]}`"
                    if c.representative_evidence_id
                    else ""
                )
                + (f" — nối bởi {dau_hieu}" if dau_hieu else "")
            )
    return ra


def to_metrics_csv(
    report: BilingualReport, *, nguong: float = EEC_CANH_BAO
) -> str:
    """Bảng chỉ số dạng CSV, để dán thẳng vào phần thực nghiệm của luận văn.

    Có BOM UTF-8 vì Excel trên Windows mở CSV không BOM sẽ hỏng dấu tiếng Việt.
    """
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(
        [
            "stt_nhan_dinh",
            "claim_id",
            "raw_source_count",
            "effective_evidence_count",
            "independence_ratio",
            "so_cum",
            "formula",
            "duoi_nguong_eec",
            # Thêm 26/09/2026 — nối vào CUỐI để script đọc theo vị trí cột không vỡ.
            "eir_chuan_hoa",
            "so_nguon_goc",
            "don_nguon_goc",
        ]
    )
    thu_tu = {st.claim_id: i for i, st in enumerate(report.statements, 1)}
    for m in report.evidence_metrics:
        w.writerow(
            [
                thu_tu.get(m.claim_id, ""),
                m.claim_id,
                m.raw_source_count,
                f"{m.effective_evidence_count:.4f}",
                f"{m.independence_ratio:.4f}",
                len(m.clusters),
                m.formula,
                int(m.effective_evidence_count < nguong),
                "" if m.eir_chuan_hoa is None else f"{m.eir_chuan_hoa:.4f}",
                "" if m.so_nguon_goc is None else m.so_nguon_goc,
                "" if m.don_nguon_goc is None else int(m.don_nguon_goc),
            ]
        )
    return "\ufeff" + buf.getvalue()
