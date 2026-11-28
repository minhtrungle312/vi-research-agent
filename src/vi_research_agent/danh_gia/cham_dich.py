"""Đối chiếu điểm mô hình chấm chất lượng bản dịch Việt → Anh với điểm người (15/11/2026).

Mẫu cố định ``data/nhan/cham_dich_mau.json``: 10 câu hỏi phat_lai50 (20%, 2 câu/lĩnh
vực), 5 câu ngẫu nhiên + tóm tắt mỗi câu hỏi, cộng các câu lệch số thật đã biết
(``nguon_mau = lech_so_da_biet``, để thang điểm có phương sai; báo cáo tách riêng).
Người và mô hình chấm (``llm.scoring``, khác hãng với mô hình viết) dùng CHUNG
thang dưới đây; người chấm mù (phiếu không có điểm mô hình).
"""
from __future__ import annotations

import json
from typing import Optional

import numpy as np

LOI = ("khong", "thieu_chi_tiet", "them_chi_tiet", "sai_so_lieu", "sai_thuat_ngu", "sai_nghia", "khac")

THANG = """\
ĐÚNG NGHĨA (bản tiếng Anh so với bản tiếng Việt), 1–5:
  5 = đầy đủ, đúng mọi ý, số liệu, tên riêng, số hiệu văn bản, mốc thời gian
  4 = đúng ý chính; lệch một chi tiết nhỏ KHÔNG đổi nghĩa (lược một từ bổ nghĩa, đổi cách diễn đạt)
  3 = thiếu, thêm hoặc sai MỘT chi tiết đáng kể (một con số, mốc thời gian, số hiệu văn bản, chủ thể)
  2 = sai nghĩa một phần quan trọng, hoặc lệch nhiều chi tiết
  1 = sai nghĩa hoặc thiếu phần lớn nội dung
TỰ NHIÊN (chỉ xét tiếng Anh), 1–5:
  5 = như người bản ngữ viết; 4 = tự nhiên, vài chỗ hơi cứng; 3 = hiểu được nhưng rõ là dịch
  2 = vụng, khó đọc; 1 = khó hiểu
LỖI CHÍNH (một nhãn): khong | thieu_chi_tiet | them_chi_tiet | sai_so_lieu | sai_thuat_ngu | sai_nghia | khac
"""

PROMPT = ("Bạn chấm chất lượng bản dịch tiếng Anh của một đoạn trong báo cáo nghiên cứu tiếng Việt. "
          "Chỉ so bản Anh với bản Việt (không đánh giá nội dung đúng sai ngoài đời).\n\n" + THANG +
          "\nTrả JSON: {\"dung_nghia\": 1-5, \"tu_nhien\": 1-5, \"loi\": \"<một nhãn>\", \"ly_do\": \"<= 25 từ\"}")


def cham_mot(item: dict, llm) -> dict:
    from ..llm.base import LLMMessage

    noi_dung = f"--- Bản tiếng Việt ---\n{item['vi']}\n\n--- Bản tiếng Anh ---\n{item['en']}"
    raw = llm.complete_json([LLMMessage(role="user", content=noi_dung)], system=PROMPT, max_tokens=1024)
    d = {"ma": item["ma"], "dung_nghia": int(raw["dung_nghia"]), "tu_nhien": int(raw["tu_nhien"]),
         "loi": str(raw.get("loi") or "khac").strip(), "ly_do": str(raw.get("ly_do") or "")}
    if not (1 <= d["dung_nghia"] <= 5 and 1 <= d["tu_nhien"] <= 5):
        raise ValueError(f"điểm ngoài thang: {raw}")
    if d["loi"] not in LOI:
        d["loi"] = "khac"
    return d


def kappa_bac_hai(a, b, k: int = 5) -> Optional[float]:
    a, b = np.asarray(a, int) - 1, np.asarray(b, int) - 1
    if len(a) == 0:
        return None
    O = np.zeros((k, k))
    for x, y in zip(a, b):
        O[x, y] += 1
    W = np.array([[(i - j) ** 2 for j in range(k)] for i in range(k)]) / (k - 1) ** 2
    E = np.outer(O.sum(1), O.sum(0)) / O.sum()
    mau = (W * E).sum()
    return None if mau == 0 else float(1 - (W * O).sum() / mau)


def doi_chieu(nguoi: dict, mo_hinh: dict, nguon_mau: dict, B: int = 2000, seed: int = 20261115) -> dict:
    """``nguoi``/``mo_hinh``: ma -> {dung_nghia, tu_nhien, loi}. Trả chỉ số theo tiêu chí."""
    from scipy.stats import spearmanr

    rng = np.random.default_rng(seed)
    ma = sorted(set(nguoi) & set(mo_hinh))
    ra = {"so_muc": len(ma), "theo_nguon_mau": {}}
    for tc in ("dung_nghia", "tu_nhien"):
        h = np.array([nguoi[m][tc] for m in ma]); g = np.array([mo_hinh[m][tc] for m in ma])
        rho = spearmanr(h, g).statistic if len(set(h)) > 1 and len(set(g)) > 1 else float("nan")
        bs = []
        for _ in range(B):
            i = rng.integers(0, len(ma), len(ma))
            if len(set(h[i])) > 1 and len(set(g[i])) > 1:
                bs.append(spearmanr(h[i], g[i]).statistic)
        ra[tc] = dict(
            spearman=float(rho), spearman_ktc=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))] if bs else None,
            kappa_bac_hai=kappa_bac_hai(h, g), trung_khop=float((h == g).mean()), lech_toi_da_1=float((abs(h - g) <= 1).mean()),
            tb_nguoi=float(h.mean()), tb_mo_hinh=float(g.mean()), mo_hinh_tru_nguoi=float((g - h).mean()),
        )
    phat = lambda d, m: d[m]["dung_nghia"] <= 3
    ra["phat_hien_loi_dang_ke"] = dict(  # điểm đúng nghĩa ≤ 3 = có lỗi đáng kể
        nguoi_co_loi=int(sum(phat(nguoi, m) for m in ma)), mo_hinh_co_loi=int(sum(phat(mo_hinh, m) for m in ma)),
        ca_hai=int(sum(phat(nguoi, m) and phat(mo_hinh, m) for m in ma)),
    )
    for nm in sorted(set(nguon_mau.values())):
        mm = [m for m in ma if nguon_mau.get(m) == nm]
        ra["theo_nguon_mau"][nm] = dict(n=len(mm), dung_nghia_nguoi=float(np.mean([nguoi[m]["dung_nghia"] for m in mm])) if mm else None,
                                        dung_nghia_mo_hinh=float(np.mean([mo_hinh[m]["dung_nghia"] for m in mm])) if mm else None)
    ra["loi_trung"] = float(np.mean([nguoi[m]["loi"] == mo_hinh[m]["loi"] for m in ma])) if ma else None
    return ra
