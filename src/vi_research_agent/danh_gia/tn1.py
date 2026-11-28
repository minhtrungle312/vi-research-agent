"""TN1 (RQ1) — xử lý văn bản tiếng Việt bị mất chữ â ảnh hưởng thế nào tới bóc tách?

Thí nghiệm ở mức BƯỚC (phương án A, 14/11/2026): cùng một nguồn, cùng kế hoạch
nghiên cứu, cùng prompt và mô hình bóc tách; chỉ đổi văn bản đầu vào:

* ``loi``       — văn bản API tìm kiếm trả về (mất chữ â);
* ``khoi_phuc`` — văn bản lỗi sau ``preprocessing/khoi_phuc_a.py``;
* ``tai_lai``   — văn bản tải lại trực tiếp từ trang gốc.

Mẫu: ``data/eval/tn1_mau_tai_lai.json.gz`` (284 cặp nguồn–câu hỏi của
phat_lai50). Chỉ số mỗi lượt: số bằng chứng giữ lại, số trích dẫn bị loại vì
không nguyên văn, số nhận định, số trích dẫn còn chữ lỗi.

Trục "tách từ" của TN1 KHÔNG cần chạy: ``segmented_tokens`` chỉ được ghi vào
bằng chứng, không bước nào đọc lại (so sánh nội dung đều dùng BGE-M3).
"""
from __future__ import annotations

import gzip
import json
import re
from pathlib import Path
from typing import Optional

import numpy as np

DIEU_KIEN = ("loi", "khoi_phuc", "tai_lai")
_NGUYEN_AM = re.compile(r"[aăâeêioôơuưyáàảãạắằẳẵặấầẩẫậéèẻẽẹếềểễệíìỉĩịóòỏõọốồổỗộớờởỡợúùủũụứừửữựýỳỷỹỵ]", re.I)
_TU = re.compile(r"[^\W\d_]+")


def doc_mau(path: str | Path) -> dict:
    with gzip.open(path, "rt", encoding="utf-8") as f:
        return json.load(f)


def tu_vung_sach(van_ban_sach: str) -> set[str]:
    return {w.lower() for w in _TU.findall(van_ban_sach or "")}


def so_tu_loi(van_ban: str, tu_sach: set[str]) -> int:
    """Số từ mất â trong ``van_ban``, đối chiếu ĐỘC LẬP với bản tải lại sạch của
    cùng nguồn: từ ``w`` bị tính khi ``w`` không có trong bản sạch nhưng một
    dạng chèn "â" của nó có. Không dùng bộ khôi phục làm thước đo (nếu dùng,
    điều kiện khôi phục luôn tự chấm 0)."""
    n = 0
    for w in _TU.findall(van_ban or ""):
        l = w.lower()
        if l in tu_sach or "â" in l:
            continue
        if any(l[:i] + "â" + l[i:] in tu_sach for i in range(len(l))):
            n += 1
    return n


def chay_mot(item: dict, dieu_kien: str, llm, embedding_model, config) -> dict:
    """Bóc tách MỘT nguồn với văn bản của ``dieu_kien``; trả bản ghi.

    ``dieu_kien`` có hậu tố ``+loc`` (vd ``khoi_phuc+loc``) = cùng văn bản nhưng
    bật lọc phần thừa trước khi cắt cửa sổ (preprocessing/loc_phan_thua.py)."""
    van_ban_cua, _, hau_to = dieu_kien.partition("+")
    loc = hau_to == "loc"
    from ..models.schemas import ResearchPlan, Source
    from ..pipeline.step3_extraction import extract_evidence

    plan = ResearchPlan.model_validate(item["plan"])
    src = Source(id=item["id"].split("|", 1)[1], url=item["url"], title=item.get("title") or "",
                 raw_text=item["van_ban"][van_ban_cua], language=item.get("language") or "vi")
    claims, evidence, tk = extract_evidence(
        plan, [src], llm, embedding_model,
        word_segmenter=config.preprocessing.word_segmenter,
        loc_phan_thua=loc,
        claim_similarity_threshold=config.claim_deduplication.similarity_threshold,
        bien_the_prompt=config.llm.buoc3.prompt_boc_tach,
        so_khop=config.llm.buoc3.so_khop_trich_dan,
    )
    tkd = tk.model_dump() if hasattr(tk, "model_dump") else dict(tk)
    sach = tu_vung_sach(item["van_ban"]["tai_lai"])
    return dict(
        id=item["id"], dieu_kien=dieu_kien, cau_hoi=item["cau_hoi"],
        so_nhan_dinh=len(claims), so_bang_chung=len(evidence),
        so_trich_dan_loai=tkd.get("so_trich_dan_khong_nguyen_van", 0),
        so_trich_dan_noi_long=tkd.get("so_trich_dan_khop_noi_long", 0),
        so_json_hong=tkd.get("so_nguon_json_hong", 0),
        so_trich_dan_con_loi=sum(1 for e in evidence if so_tu_loi(e.quote, sach)),
        so_tu_loi_trong_trich_dan=sum(so_tu_loi(e.quote, sach) for e in evidence),
        nhan_dinh=[c.text for c in claims][:30], trich_dan=[e.quote for e in evidence][:30],
        thong_ke=tkd,
    )


CHI_SO = ("so_bang_chung", "so_nhan_dinh", "so_trich_dan_loai", "so_trich_dan_con_loi")


def tong_hop(ban_ghi: list[dict], B: int = 2000, seed: int = 20261114, dieu_kien=None) -> dict:
    """Trung bình mỗi nguồn theo điều kiện + hiệu ghép cặp (bootstrap theo nguồn)."""
    theo: dict[str, dict[str, dict]] = {}
    for r in ban_ghi:
        theo.setdefault(r["id"], {})[r["dieu_kien"]] = r
    DIEU_KIEN = tuple(dieu_kien or [d for d in ("loi", "khoi_phuc", "khoi_phuc+loc", "tai_lai") if any(d in v for v in theo.values())])
    du = [v for v in theo.values() if all(d in v for d in DIEU_KIEN)]
    CAP = [(a, b) for a, b in (("tai_lai", "loi"), ("khoi_phuc", "loi"), ("khoi_phuc", "tai_lai"),
                                 ("khoi_phuc+loc", "khoi_phuc"), ("khoi_phuc+loc", "tai_lai")) if a in DIEU_KIEN and b in DIEU_KIEN]
    ra: dict = {"so_nguon_du_3_dieu_kien": len(du), "dieu_kien": list(DIEU_KIEN)}
    if not du:
        return ra
    rng = np.random.default_rng(seed)
    for cs in CHI_SO:
        M = {d: np.array([v[d][cs] for v in du], float) for d in DIEU_KIEN}
        ra[cs] = {d: float(M[d].mean()) for d in DIEU_KIEN}
        ra[cs]["tong"] = {d: float(M[d].sum()) for d in DIEU_KIEN}
        for a, b in CAP:
            h = M[a] - M[b]
            bs = [h[rng.integers(0, len(h), len(h))].mean() for _ in range(B)]
            ra[cs][f"{a}-{b}"] = dict(hieu=float(h.mean()), ktc=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
    tl = {d: sum(v[d]["so_trich_dan_loai"] for v in du) / max(1, sum(v[d]["so_trich_dan_loai"] + v[d]["so_bang_chung"] for v in du)) for d in DIEU_KIEN}
    ra["ty_le_trich_dan_bi_loai"] = tl
    return ra
