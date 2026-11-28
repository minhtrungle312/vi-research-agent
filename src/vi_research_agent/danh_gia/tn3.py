"""TN3 (RQ3) — EEC có dự báo nhận định đúng/sai tốt hơn số nguồn thô không?

Thiết kế (14/11/2026)
---------------------
Mỗi nhận định ViFactCheck (Supported/Refuted, mẫu cố định
``data/eval/tn3_mau_vifactcheck.json``):

1. **Tìm**: một truy vấn = chính nhận định. Chặn rò rỉ (``che_do_chan``): mặc
   định "bai_goc" — bỏ đúng bài gốc + mọi nguồn chép nguyên văn đoạn bằng chứng
   vàng, chặn ở API các trang đăng lại bộ dữ liệu; "mien" — chặn cả 9 báo gốc
   (câu chữ đề cương; chạy thử cho quá ít nguồn). Nguồn mạng xã hội bị loại như
   trong tác tử.
2. **Lập trường**: với mỗi nguồn, chọn tối đa 2 đoạn gần nhận định nhất (BGE-M3)
   và hỏi mô hình bóc tách: nguồn ỦNG HỘ (khớp mọi chi tiết), BÁC BỎ (cùng sự
   việc nhưng khác ít nhất một chi tiết) hay KHÔNG RÕ, kèm trích dẫn nguyên văn.
   Trích dẫn được kiểm lại trên văn bản nguồn (khớp nới lỏng như bước 3); trích
   không khớp thì không được tính.
   Vì sao không dùng thẳng bước 3: bước 3 bóc tách nhận định CỦA NGUỒN, nên với
   nhận định bị sửa (1930 thay vì 1936) nguồn chỉ cho ra bản đúng — không có
   cách gắn nó với nhận định cần kiểm.
3. **EEC**: hai nhận định giả "ủng hộ" và "bác bỏ"; trích dẫn của từng nhóm đi
   qua đúng bước 4–5 của tác tử (``merge_evidence`` + ``evaluate_evidence``,
   cùng cấu hình). Chạy lại offline được khi đổi θ — mọi thứ cần thiết (văn bản
   nguồn, trích dẫn, vector nhúng) được lưu trong bản ghi.

Đầu ra: AUC phân biệt Supported/Refuted của EEC so với số nguồn thô (ủng hộ,
và hiệu ủng hộ − bác bỏ), bootstrap ghép cặp theo nhận định; ECE của độ tin cậy
hiệu chỉnh bằng hồi quy logistic (khớp trên nửa A, đo trên nửa B).
"""
from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Optional

import numpy as np

from ..llm.base import LLMMessage
from ..models.schemas import Claim, ExtractedEvidence, Source, SourceLanguage
from ..pipeline.prompt_boc_tach import khop_noi_long
from ..preprocessing.ngon_ngu import ngon_ngu_trich_dan
from ..search.loai_nguon import la_mang_xa_hoi, mien_cua

# Trang có thể đăng lại chính bộ dữ liệu (lộ nhãn), chặn thêm ngoài 9 báo gốc.
MIEN_DU_LIEU = ["huggingface.co", "github.com", "arxiv.org", "aclanthology.org", "paperswithcode.com", "kaggle.com"]

# Miền luôn bỏ ở hậu kiểm: trang của chính Tavily lẫn vào kết quả (chạy thử 14/11/2026).
MIEN_LUON_BO = ["tavily.com"]
# "bai_goc" (mặc định từ 14/11/2026): chỉ bỏ ĐÚNG bài gốc + bản chép đoạn bằng chứng
#   vàng; bài khác của 9 báo được giữ (đăng lại giữa các báo lớn là thứ EEC cần đo).
# "mien": chặn cả 9 báo như câu chữ đề cương — chạy thử 20 nhận định chỉ 1/20 có
#   ≥ 2 nguồn ủng hộ (ket_qua/tn3/tn3_thu_chan_mien).
CHE_DO_CHAN = ("bai_goc", "mien")

ID_UNG_HO = "tn3_ung_ho"
ID_BAC_BO = "tn3_bac_bo"
LAP_TRUONG = ("ung_ho", "bac_bo", "khong_ro")

PROMPT_LAP_TRUONG_V1 = """Bạn kiểm chứng MỘT nhận định tiếng Việt dựa trên các đoạn trích từ nhiều nguồn web.
Với MỖI nguồn, xếp một trong ba lập trường:
- "ung_ho": nguồn khẳng định đúng nhận định — MỌI chi tiết quan trọng (con số, ngày tháng, tên người, tên tổ chức, địa điểm, quan hệ nhân quả) đều khớp.
- "bac_bo": nguồn nói về CÙNG sự việc nhưng ít nhất một chi tiết quan trọng KHÁC với nhận định (ví dụ năm 1936 thay vì 1930, 5 người thay vì 3 người), hoặc nói rõ điều ngược lại.
- "khong_ro": nguồn không nói về sự việc này, chỉ khớp một phần mà không xác nhận/bác bỏ được, hoặc nói về sự việc khác.
Chỉ dựa vào nội dung đoạn trích, KHÔNG dùng hiểu biết riêng. Không chắc thì chọn "khong_ro".
Với "ung_ho" và "bac_bo", chép NGUYÊN VĂN một đoạn liền mạch (≤ 300 ký tự) từ đoạn trích của nguồn đó làm căn cứ: không ghép câu, không thêm "...", không sửa chính tả.
Trả về JSON đúng dạng: {"ket_qua": [{"nguon": 1, "lap_truong": "ung_ho|bac_bo|khong_ro", "trich": "..."}]} — mỗi nguồn đúng một mục."""

# v2 (14/11/2026): chạy thử v1 có ~9/11 lượt "bác bỏ" sai vì nguồn nói về SỰ VIỆC
# KHÁC (vụ án khác chỉ trùng số tiền, cuộc thi khác có tỷ lệ chấm khác).
# v3 (14/11/2026, TN3 tin giả có thật): bài bác bỏ thường nhắc lại nguyên văn tin đồn.
PROMPT_LAP_TRUONG = """Bạn kiểm chứng MỘT nhận định tiếng Việt dựa trên các đoạn trích từ nhiều nguồn web.
BƯỚC 1 — cùng sự việc? Nguồn chỉ được xét tiếp nếu nói về ĐÚNG sự việc trong nhận định: cùng chủ thể (người, tổ chức, địa phương), cùng sự kiện/vụ việc/văn bản, cùng thời kỳ. Nguồn nói về sự kiện khác, địa phương khác, vụ án khác, năm khác, hoặc chỉ cùng chủ đề chung → "khong_ro", DÙ con số hay chi tiết trùng hoặc lệch với nhận định.
BƯỚC 2 — chỉ với nguồn cùng sự việc:
- "ung_ho": nguồn khẳng định đúng nhận định — MỌI chi tiết quan trọng (con số, ngày tháng, tên người, tên tổ chức, địa điểm, quan hệ nhân quả) đều khớp. Khác cách diễn đạt hoặc khác ngôn ngữ vẫn là ủng hộ.
- "bac_bo": nguồn nêu rõ một chi tiết quan trọng KHÁC với nhận định cho CÙNG sự việc (ví dụ cùng buổi lễ nhưng năm 1936 thay vì 1930), hoặc nói rõ điều ngược lại.
- "khong_ro": cùng sự việc nhưng không đủ để xác nhận hay bác bỏ chi tiết của nhận định.
BÀI NHẮC LẠI ĐỂ BÁC BỎ: nếu nguồn chỉ thuật lại nhận định như một tin đồn / thông tin lan truyền rồi khẳng định là sai, không có căn cứ, hoặc cơ quan chức năng đã bác bỏ → "bac_bo", và trích câu BÁC BỎ (không trích câu thuật lại tin đồn). Nguồn chỉ thuật lại tin đồn ("mạng xã hội lan truyền rằng…") mà KHÔNG tự khẳng định đúng → "khong_ro".
Chỉ dựa vào nội dung đoạn trích, KHÔNG dùng hiểu biết riêng. Không chắc thì chọn "khong_ro".
Với "ung_ho" và "bac_bo", chép NGUYÊN VĂN một đoạn liền mạch (≤ 300 ký tự) từ đoạn trích của nguồn đó làm căn cứ — đoạn phải chứa chi tiết quyết định: không ghép câu, không thêm "...", không sửa chính tả.
Trả về JSON đúng dạng: {"ket_qua": [{"nguon": 1, "lap_truong": "ung_ho|bac_bo|khong_ro", "trich": "..."}]} — mỗi nguồn đúng một mục."""
# v2 giữ nguyên để tái lập các đợt ViFactCheck.
PROMPT_LAP_TRUONG_V2 = """Bạn kiểm chứng MỘT nhận định tiếng Việt dựa trên các đoạn trích từ nhiều nguồn web.
BƯỚC 1 — cùng sự việc? Nguồn chỉ được xét tiếp nếu nói về ĐÚNG sự việc trong nhận định: cùng chủ thể (người, tổ chức, địa phương), cùng sự kiện/vụ việc/văn bản, cùng thời kỳ. Nguồn nói về sự kiện khác, địa phương khác, vụ án khác, năm khác, hoặc chỉ cùng chủ đề chung → "khong_ro", DÙ con số hay chi tiết trùng hoặc lệch với nhận định.
BƯỚC 2 — chỉ với nguồn cùng sự việc:
- "ung_ho": nguồn khẳng định đúng nhận định — MỌI chi tiết quan trọng (con số, ngày tháng, tên người, tên tổ chức, địa điểm, quan hệ nhân quả) đều khớp. Khác cách diễn đạt hoặc khác ngôn ngữ vẫn là ủng hộ.
- "bac_bo": nguồn nêu rõ một chi tiết quan trọng KHÁC với nhận định cho CÙNG sự việc (ví dụ cùng buổi lễ nhưng năm 1936 thay vì 1930), hoặc nói rõ điều ngược lại.
- "khong_ro": cùng sự việc nhưng không đủ để xác nhận hay bác bỏ chi tiết của nhận định.
Chỉ dựa vào nội dung đoạn trích, KHÔNG dùng hiểu biết riêng. Không chắc thì chọn "khong_ro".
Với "ung_ho" và "bac_bo", chép NGUYÊN VĂN một đoạn liền mạch (≤ 300 ký tự) từ đoạn trích của nguồn đó làm căn cứ — đoạn phải chứa chi tiết quyết định: không ghép câu, không thêm "...", không sửa chính tả.
Trả về JSON đúng dạng: {"ket_qua": [{"nguon": 1, "lap_truong": "ung_ho|bac_bo|khong_ro", "trich": "..."}]} — mỗi nguồn đúng một mục."""
PHIEN_BAN_PROMPT = "v3"


def _chuan_url(u: str) -> str:
    u = (u or "").strip().lower().split("#")[0].split("?")[0].rstrip("/")
    return re.sub(r"^https?://(www\.|m\.)?", "", u)


def la_ban_sao_bai_goc(van_ban: str, bang_chung_vang: Optional[str], so_tu: int = 12) -> bool:
    """Nguồn chứa nguyên văn (khớp nới lỏng) một dãy ``so_tu`` từ liên tiếp của
    đoạn bằng chứng vàng → bản chép bài gốc. Theo cửa sổ từ chứ không theo câu:
    bằng chứng vàng của ViFactCheck thường là nhiều mảnh câu nối liền không dấu
    chấm, nên một "câu" có thể vắt qua hai đoạn không liền nhau của bài."""
    if not bang_chung_vang or not van_ban:
        return False
    tu = bang_chung_vang.split()
    if len(tu) < so_tu:
        return False
    dau = sorted(set(range(0, len(tu) - so_tu + 1, 2)) | {len(tu) - so_tu})  # luôn xét cửa sổ cuối
    return any(khop_noi_long(" ".join(tu[i:i + so_tu]), van_ban) is not None for i in dau)


# ---------------------------------------------------------------------------
# Mẫu
# ---------------------------------------------------------------------------

def doc_mau(path: Path | str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def mien_chan(mau: dict) -> list[str]:
    return sorted(set(mau.get("mien_vifactcheck") or []) | set(MIEN_DU_LIEU))


# ---------------------------------------------------------------------------
# Bước 2: chọn đoạn gần nhận định
# ---------------------------------------------------------------------------

_CAU = re.compile(r"(?<=[.!?…])\s+|\n+")


def cat_doan(van_ban: str, do_dai: int = 600) -> list[str]:
    """Cắt văn bản thành các đoạn ~``do_dai`` ký tự theo ranh giới câu."""
    cau = [c.strip() for c in _CAU.split(van_ban or "") if c and c.strip()]
    doan, hien = [], ""
    for c in cau:
        if hien and len(hien) + 1 + len(c) > do_dai:
            doan.append(hien)
            hien = c
        else:
            hien = f"{hien} {c}".strip()
    if hien:
        doan.append(hien)
    return [d[: do_dai * 2] for d in doan]


def chon_doan(claim: str, sources: list[Source], embedding_model, so_doan: int = 2, toi_da_moi_nguon: int = 60) -> dict[str, list[str]]:
    """Mỗi nguồn: ``so_doan`` đoạn có cosine cao nhất với nhận định (giữ thứ tự xuất hiện)."""
    ra: dict[str, list[str]] = {}
    tat_ca: list[tuple[str, int, str]] = []
    for s in sources:
        ds = cat_doan(s.raw_text)[:toi_da_moi_nguon]
        tat_ca += [(s.id, i, d) for i, d in enumerate(ds)]
    if not tat_ca:
        return ra
    vec = embedding_model.encode([claim] + [d for _, _, d in tat_ca])
    diem = np.asarray(vec[1:]) @ np.asarray(vec[0])
    theo_nguon: dict[str, list[tuple[float, int, str]]] = {}
    for (sid, i, d), sc in zip(tat_ca, diem):
        theo_nguon.setdefault(sid, []).append((float(sc), i, d))
    for sid, ds in theo_nguon.items():
        top = sorted(ds, key=lambda x: -x[0])[:so_doan]
        ra[sid] = [d for _, _, d in sorted(top, key=lambda x: x[1])]
    return ra


def prompt_nguoi_dung(claim: str, sources: list[Source], doan: dict[str, list[str]]) -> str:
    phan = [f"NHẬN ĐỊNH: {claim}", ""]
    for i, s in enumerate(sources, 1):
        phan.append(f"--- Nguồn {i} ({mien_cua(s.url)}; {s.title[:120]}) ---")
        phan += [f"[đoạn] {d}" for d in doan.get(s.id, [])]
        phan.append("")
    return "\n".join(phan)


# ---------------------------------------------------------------------------
# Bước 3: lập trường → bằng chứng
# ---------------------------------------------------------------------------

def doc_lap_truong(payload: Any, sources: list[Source], doan: dict[str, list[str]]) -> list[dict]:
    """Chuẩn hoá phản hồi mô hình; trích dẫn được kiểm trên ĐOẠN đã đưa cho mô
    hình rồi trên toàn văn (khớp nới lỏng, trả đoạn gốc của nguồn)."""
    items = (payload or {}).get("ket_qua") if isinstance(payload, dict) else None
    ra: dict[int, dict] = {}
    for it in items or []:
        try:
            i = int(it.get("nguon"))
        except (TypeError, ValueError):
            continue
        if not 1 <= i <= len(sources) or i in ra:
            continue
        lt = str(it.get("lap_truong") or "khong_ro").strip().lower()
        lt = lt if lt in LAP_TRUONG else "khong_ro"
        s = sources[i - 1]
        trich = str(it.get("trich") or "").strip()
        goc = None
        if lt != "khong_ro" and trich:
            goc = khop_noi_long(trich, "\n".join(doan.get(s.id, []))) or khop_noi_long(trich, s.raw_text)
        ra[i] = dict(source_id=s.id, lap_truong=lt, trich=trich, trich_goc=goc, trich_khop=goc is not None)
    for i, s in enumerate(sources, 1):  # nguồn mô hình bỏ sót = không rõ
        ra.setdefault(i, dict(source_id=s.id, lap_truong="khong_ro", trich="", trich_goc=None, trich_khop=False, bo_sot=True))
    return [ra[i] for i in sorted(ra)]


def bang_chung_tu_lap_truong(lap_truong: list[dict], sources: list[Source], embedding_model, segment=None) -> tuple[list[Claim], list[ExtractedEvidence]]:
    by_id = {s.id: s for s in sources}
    claims = {ID_UNG_HO: Claim(id=ID_UNG_HO, text="ủng hộ"), ID_BAC_BO: Claim(id=ID_BAC_BO, text="bác bỏ")}
    ev: list[ExtractedEvidence] = []
    for lt in lap_truong:
        if lt["lap_truong"] == "khong_ro" or not lt.get("trich_khop"):
            continue
        cid = ID_UNG_HO if lt["lap_truong"] == "ung_ho" else ID_BAC_BO
        s = by_id[lt["source_id"]]
        e = ExtractedEvidence(source_id=s.id, claim_id=cid, quote=lt["trich_goc"],
                              language=ngon_ngu_trich_dan(lt["trich_goc"], s.language))
        if segment is not None and e.language == SourceLanguage.VI:
            e.segmented_tokens = segment(e.quote)
        ev.append(e)
        claims[cid].evidence_ids.append(e.id)
    if ev:
        for e, v in zip(ev, embedding_model.encode([e.quote for e in ev])):
            e.embedding = np.asarray(v).tolist()
    return list(claims.values()), ev


# ---------------------------------------------------------------------------
# Một nhận định (gọi API) — dùng ở scripts/tn3_chay.py
# ---------------------------------------------------------------------------

def xu_ly_nhan_dinh(item: dict, *, search, llm, embedding_model, chan: list[str], mien_mxh=None,
                    so_ket_qua: int = 8, segment=None, max_tokens: int = 4096, che_do_chan: str = "bai_goc",
                    system: Optional[str] = None) -> dict:
    """``chan``: miền chặn ở API. Với ``che_do_chan="bai_goc"`` nơi gọi chỉ truyền
    các trang dữ liệu (MIEN_DU_LIEU); bài gốc (``item["url_goc"]``) và bản chép
    đoạn bằng chứng vàng (``item["bang_chung_vang"]``) bị bỏ ở hậu kiểm. Bằng
    chứng vàng KHÔNG bao giờ được đưa cho mô hình."""
    if che_do_chan not in CHE_DO_CHAN:
        raise ValueError(f"che_do_chan = {che_do_chan!r}")
    claim = item["claim"]
    truy_van = claim[:380]
    sources = search.search(truy_van, max_results=so_ket_qua, exclude_domains=chan)
    loai = Counter()
    giu: list[Source] = []
    da_url = set()
    url_goc = _chuan_url(item.get("url_goc", ""))
    nguon_bo: list[dict] = []
    for s in sources:
        truoc = sum(loai.values())
        m = mien_cua(s.url)
        if any(m == c or m.endswith("." + c) for c in chan):
            loai["mien_bi_chan"] += 1; _ly_do_cuoi = "mien_bi_chan"  # phòng khi API không tôn trọng exclude_domains
        elif any(m == c or m.endswith("." + c) for c in MIEN_LUON_BO):
            loai["trang_cong_cu_tim"] += 1; _ly_do_cuoi = "trang_cong_cu_tim"
        elif che_do_chan == "bai_goc" and url_goc and _chuan_url(s.url) == url_goc:
            loai["bai_goc"] += 1; _ly_do_cuoi = "bai_goc"
        elif che_do_chan == "bai_goc" and la_ban_sao_bai_goc(s.raw_text, item.get("bang_chung_vang")):
            loai["ban_sao_bai_goc"] += 1; _ly_do_cuoi = "ban_sao_bai_goc"
        elif la_mang_xa_hoi(s.url, mien_mxh):
            loai["mang_xa_hoi"] += 1; _ly_do_cuoi = "mang_xa_hoi"
        elif not (s.raw_text or "").strip():
            loai["khong_noi_dung"] += 1; _ly_do_cuoi = "khong_noi_dung"
        elif s.url in da_url:
            loai["trung_url"] += 1; _ly_do_cuoi = "trung_url"
        else:
            da_url.add(s.url)
            s.raw_text = s.raw_text[:30000]
            giu.append(s)
        if sum(loai.values()) > truoc:
            nguon_bo.append(dict(url=s.url, ly_do=_ly_do_cuoi))
    rec: dict[str, Any] = dict(id=item["id"], nhan=item["nhan"], claim=claim, truy_van=truy_van,
                               so_ket_qua_tim=len(sources), nguon_bi_loai=dict(loai), nguon_bo=nguon_bo, che_do_chan=che_do_chan,
                               phien_ban_prompt=PHIEN_BAN_PROMPT if system is None else "tuy_chinh")
    if not giu:
        rec.update(sources=[], doan={}, lap_truong=[], claims=[], evidence=[], phan_hoi=None)
        return rec
    doan = chon_doan(claim, giu, embedding_model)
    payload = llm.complete_json([LLMMessage(role="user", content=prompt_nguoi_dung(claim, giu, doan))],
                                system=system or PROMPT_LAP_TRUONG, max_tokens=max_tokens)
    lt = doc_lap_truong(payload, giu, doan)
    claims, ev = bang_chung_tu_lap_truong(lt, giu, embedding_model, segment)
    rec.update(sources=[s.model_dump(mode="json") for s in giu], doan=doan, lap_truong=lt, phan_hoi=payload,
               claims=[c.model_dump(mode="json") for c in claims], evidence=[e.model_dump(mode="json") for e in ev])
    return rec


# ---------------------------------------------------------------------------
# Offline: đặc trưng từ bản ghi
# ---------------------------------------------------------------------------

def dac_trung(rec: dict, merging_cfg, *, formula: str, edge_threshold: float, bang_chung_vang: Optional[str] = None) -> dict:
    from ..pipeline.step4_evidence_merging import merge_evidence
    from ..pipeline.step5_evidence_evaluation import evaluate_evidence

    sources = [Source.model_validate(s) for s in rec.get("sources") or []]
    claims = [Claim.model_validate(c) for c in rec.get("claims") or []]
    ev = [ExtractedEvidence.model_validate(e) for e in rec.get("evidence") or []]
    lt = rec.get("lap_truong") or []
    ung = {x["source_id"] for x in lt if x["lap_truong"] == "ung_ho" and x.get("trich_khop")}
    bac = {x["source_id"] for x in lt if x["lap_truong"] == "bac_bo" and x.get("trich_khop")}
    eec = {ID_UNG_HO: 0.0, ID_BAC_BO: 0.0}
    so_canh = 0
    if ev:
        g, edges, cum = merge_evidence(claims, ev, sources, merging_cfg)
        so_canh = len(edges)
        for m in evaluate_evidence(claims, g, cum, formula=formula, edge_threshold=edge_threshold):
            eec[m.claim_id] = float(m.effective_evidence_count)
    vang = any(la_ban_sao_bai_goc(s.raw_text, bang_chung_vang) for s in sources)
    return dict(
        id=rec["id"], nhan=rec["nhan"], y=1 if rec["nhan"] == "Supported" else 0,
        so_nguon=len(sources), n_ung_ho=len(ung), n_bac_bo=len(bac),
        eec_ung_ho=eec[ID_UNG_HO], eec_bac_bo=eec[ID_BAC_BO],
        diem_n=len(ung) - len(bac), diem_eec=eec[ID_UNG_HO] - eec[ID_BAC_BO],
        so_canh_phu_thuoc=so_canh,
        trich_khong_khop=sum(1 for x in lt if x["lap_truong"] != "khong_ro" and not x.get("trich_khop")),
        co_ban_sao_bai_goc=vang,
    )


# ---------------------------------------------------------------------------
# Chỉ số
# ---------------------------------------------------------------------------

def auc(diem: Iterable[float], y: Iterable[int]) -> float:
    """AUC = P(điểm dương > điểm âm) + 0,5·P(bằng) (Mann–Whitney, xử lý hoà)."""
    d = np.asarray(list(diem), float)
    yy = np.asarray(list(y), int)
    pos, neg = d[yy == 1], d[yy == 0]
    if len(pos) == 0 or len(neg) == 0:
        return float("nan")
    from scipy.stats import rankdata

    r = rankdata(np.concatenate([pos, neg]))
    return float((r[: len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg)))


def bootstrap_auc(df, cot_a: str, cot_b: Optional[str] = None, B: int = 2000, seed: int = 20261114) -> dict:
    rng = np.random.default_rng(seed)
    y = df["y"].to_numpy()
    a = df[cot_a].to_numpy()
    b = df[cot_b].to_numpy() if cot_b else None
    n = len(df)
    va, vd = [], []
    for _ in range(B):
        i = rng.integers(0, n, n)
        x = auc(a[i], y[i])
        va.append(x)
        if b is not None:
            vd.append(x - auc(b[i], y[i]))
    ra = dict(auc=auc(a, y), ktc=tuple(np.nanpercentile(va, [2.5, 97.5])))
    if b is not None:
        ra.update(hieu=auc(a, y) - auc(b, y), ktc_hieu=tuple(np.nanpercentile(vd, [2.5, 97.5])),
                  p_mot_phia=float(np.mean(np.asarray(vd) <= 0)))
    return ra


def _logistic(x: np.ndarray, y: np.ndarray, lap: int = 50) -> tuple[float, float]:
    """Hồi quy logistic một biến (Newton, có điều chuẩn L2 nhỏ cho ổn định)."""
    w = np.zeros(2)
    X = np.column_stack([np.ones_like(x), x])
    for _ in range(lap):
        p = 1 / (1 + np.exp(-X @ w))
        g = X.T @ (p - y) + 1e-3 * w
        H = X.T @ (X * (p * (1 - p))[:, None]) + 1e-3 * np.eye(2)
        w -= np.linalg.solve(H, g)
    return float(w[0]), float(w[1])


def ece(p: np.ndarray, y: np.ndarray, so_bin: int = 10) -> float:
    p, y = np.asarray(p, float), np.asarray(y, float)
    bins = np.minimum((p * so_bin).astype(int), so_bin - 1)
    return float(sum(abs(p[bins == k].mean() - y[bins == k].mean()) * (bins == k).sum() for k in range(so_bin) if (bins == k).any()) / len(p))


def ece_hieu_chinh(df, cot: str, nua: str = "nua") -> dict:
    """Khớp logistic p(Supported | log1p(cột)) trên nửa A, đo ECE + Brier trên nửa B."""
    A, Bd = df[df[nua] == "A"], df[df[nua] == "B"]
    f = lambda s: np.sign(s) * np.log1p(np.abs(s))
    a0, a1 = _logistic(f(A[cot].to_numpy(float)), A["y"].to_numpy(float))
    p = 1 / (1 + np.exp(-(a0 + a1 * f(Bd[cot].to_numpy(float)))))
    yb = Bd["y"].to_numpy(float)
    return dict(ece=ece(p, yb), brier=float(np.mean((p - yb) ** 2)), he_so=(a0, a1))
