"""So sánh các công thức EEC khi BIẾT đáp án: số nguồn gốc độc lập K.

Biến thể được so:
  G      Kish toàn cục, rho trung bình trên mọi cặp (đề cương §5.5.2)
  C_raw  Kish theo cụm trên đồ thị trọng số mềm, không ngưỡng (mã hiện tại
         nếu nạp thẳng noisy-OR) — kỳ vọng suy biến về G
  C_th   Kish theo cụm, cụm = thành phần liên thông sau ngưỡng theta
  CC     số thành phần liên thông sau ngưỡng theta (EEC_cc)
  V      Vendi Score bậc 1 trên ma trận tương đồng (EEC_spec)

G và C_* gọi thẳng ``compute_evidence_metrics`` của repo, không cài lại.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path(r"D:\master\Theise\agent")
sys.path.insert(0, str(ROOT / "src"))
from vi_research_agent.evidence.metrics import (  # noqa: E402
    CLUSTER_DESIGN_EFFECT,
    GLOBAL_DESIGN_EFFECT,
    compute_evidence_metrics,
)

THETA = 0.5
REPS = 400


def _graph(W: np.ndarray, theta: float | None) -> nx.Graph:
    n = len(W)
    G = nx.Graph()
    G.add_nodes_from(str(i) for i in range(n))
    for i, j in combinations(range(n), 2):
        w = W[i, j]
        if w > 0 and (theta is None or w >= theta):
            G.add_edge(str(i), str(j), weight=float(w))
    return G


def vendi(W: np.ndarray) -> float:
    K = W.copy()
    np.fill_diagonal(K, 1.0)
    lam = np.linalg.eigvalsh(K / len(K))
    lam = lam[lam > 1e-12]
    return float(np.exp(-(lam * np.log(lam)).sum()))


def cac_uoc_luong(W: np.ndarray) -> dict[str, float]:
    ids = [str(i) for i in range(len(W))]
    g_soft = _graph(W, None)
    g_th = _graph(W, THETA)
    return {
        "G": compute_evidence_metrics("c", ids, g_soft, formula=GLOBAL_DESIGN_EFFECT).effective_evidence_count,
        "C_raw": compute_evidence_metrics("c", ids, g_soft, formula=CLUSTER_DESIGN_EFFECT).effective_evidence_count,
        "C_th": compute_evidence_metrics("c", ids, g_th, formula=CLUSTER_DESIGN_EFFECT).effective_evidence_count,
        "CC": float(nx.number_connected_components(g_th)),
        "V": vendi(W),
    }


# ---- sinh ma trận trọng số -------------------------------------------------

def ma_tran(kich_thuoc: list[int], rng, *, mu_giua: float, p_fp: float,
            p_fn: float, w_trong=None) -> np.ndarray:
    """Khối theo cụm nguồn gốc. ``w_trong[c]``: vector trọng số nhãn của từng
    phần tử cụm c (None = nhiễu đều U(0.75, 1))."""
    nhan = np.repeat(np.arange(len(kich_thuoc)), kich_thuoc)
    n = len(nhan)
    W = np.zeros((n, n))
    vi_tri = np.cumsum([0] + kich_thuoc)
    for i, j in combinations(range(n), 2):
        if nhan[i] == nhan[j]:
            c = nhan[i]
            if w_trong is not None:
                a, b = i - vi_tri[c], j - vi_tri[c]
                w = min(w_trong[c][a], w_trong[c][b])
            else:
                w = rng.uniform(0.75, 1.0)
            if rng.random() < p_fn:          # cạnh bị bỏ sót → rơi về mức nền
                w = rng.beta(2, 2 * (1 - mu_giua) / mu_giua) if mu_giua > 0 else 0.0
        else:
            w = rng.beta(2, 2 * (1 - mu_giua) / mu_giua) if mu_giua > 0 else 0.0
            if rng.random() < p_fp:          # cạnh dương giả
                w = rng.uniform(0.6, 0.9)
        W[i, j] = W[j, i] = w
    return W


NHIEU = {
    "sach":        dict(mu_giua=0.0,  p_fp=0.0,  p_fn=0.0),
    "nen_0.10":    dict(mu_giua=0.10, p_fp=0.0,  p_fn=0.0),
    "nen_0.20":    dict(mu_giua=0.20, p_fp=0.0,  p_fn=0.0),
    "nen_0.20+fp": dict(mu_giua=0.20, p_fp=0.03, p_fn=0.0),
    "nen_0.20+fn": dict(mu_giua=0.20, p_fp=0.0,  p_fn=0.20),
    "nen_0.30+fp+fn": dict(mu_giua=0.30, p_fp=0.03, p_fn=0.20),
}


def kich_ban_dang_lai(rng):
    m = int(rng.choice([5, 10, 15])); r = int(rng.choice([1, 2, 3, 5]))
    return [m] + [1] * r, None


def kich_ban_ngau_nhien(rng):
    K = int(rng.integers(1, 9))
    return [int(min(15, rng.geometric(0.5))) for _ in range(K)], None


def tai_cum_that():
    d = json.loads((ROOT / "data/eval/cap_trung_lap_tieng_viet.json").read_text(encoding="utf-8"))
    w_rel = {"common_source": 0.90}
    cum = []
    for ex in d["examples"]:
        ws = [1.0] + [w_rel.get(b.get("relation_type"), 1.0) for b in ex["duplicates"]]
        cum.append(ws)
    return cum


CUM_THAT = tai_cum_that()


def kich_ban_nhan_that(rng):
    k = int(rng.integers(2, 7)); r = int(rng.integers(0, 4))
    chon = [CUM_THAT[i] for i in rng.choice(len(CUM_THAT), size=k, replace=False)]
    chon += [[1.0]] * r
    return [len(c) for c in chon], chon


KICH_BAN = {"dang_lai_hang_loat": kich_ban_dang_lai,
            "ngau_nhien": kich_ban_ngau_nhien,
            "nhan_that_16_cum": kich_ban_nhan_that}


def chay():
    rng = np.random.default_rng(20260926)
    rows = []
    for kb, sinh in KICH_BAN.items():
        for ten_nhieu, tham_so in NHIEU.items():
            for _ in range(REPS):
                kt, w_trong = sinh(rng)
                W = ma_tran(kt, rng, w_trong=w_trong, **tham_so)
                est = cac_uoc_luong(W)
                rows.append({"kich_ban": kb, "nhieu": ten_nhieu, "K": len(kt),
                             "N": sum(kt), **est})
    return pd.DataFrame(rows)


def tong_hop(df: pd.DataFrame) -> pd.DataFrame:
    out = []
    for (kb, nh), g in df.groupby(["kich_ban", "nhieu"], sort=False):
        for f in ["G", "C_raw", "C_th", "CC", "V"]:
            err = g[f] - g["K"]
            out.append({"kich_ban": kb, "nhieu": nh, "cong_thuc": f,
                        "MAE": err.abs().mean(), "sai_lech_TB": err.mean(),
                        "ty_le_trong_0.5": (err.abs() <= 0.5).mean(),
                        "spearman": spearmanr(g[f], g["K"]).statistic})
    return pd.DataFrame(out)


def tien_de():
    """Ba tính chất mà một 'số nhân chứng độc lập' phải có."""
    def W_khoi(kt):
        return ma_tran(kt, np.random.default_rng(0), mu_giua=0.0, p_fp=0.0, p_fn=0.0) * 0 + _khoi(kt)

    def _khoi(kt):
        nhan = np.repeat(np.arange(len(kt)), kt)
        W = (nhan[:, None] == nhan[None, :]).astype(float)
        np.fill_diagonal(W, 0.0)
        return W

    rows = []
    base = [10, 1, 1, 1]
    e0 = cac_uoc_luong(_khoi(base))
    e_indep = cac_uoc_luong(_khoi(base + [1]))
    e_dup = cac_uoc_luong(_khoi([11, 1, 1, 1]))
    a = cac_uoc_luong(_khoi([10, 1])); b = cac_uoc_luong(_khoi([1, 1]))
    for f in ["G", "C_th", "CC", "V"]:
        rows.append({"cong_thuc": f,
                     "EEC(10+1+1+1), đáp án 4": round(e0[f], 3),
                     "thêm 1 nguồn độc lập (kỳ vọng +1)": round(e_indep[f] - e0[f], 3),
                     "thêm 1 bản đăng lại (kỳ vọng 0)": round(e_dup[f] - e0[f], 3),
                     "cộng tính A∪B − (A+B) (kỳ vọng 0)": round(e0[f] - (a[f] + b[f]), 3)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    ax = tien_de()
    df = chay()
    tk = tong_hop(df)
    ax.to_csv("eec_tien_de.csv", index=False, encoding="utf-8-sig")
    tk.to_csv("eec_so_sanh_cong_thuc.csv", index=False, encoding="utf-8-sig")
    df.to_csv("eec_mau_tho.csv", index=False, encoding="utf-8-sig")
