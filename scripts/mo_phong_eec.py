"""Mô phỏng EEC — sinh Bảng 4.3 và Hình 4.1 (19/11/2026).

    python scripts/mo_phong_eec.py                      # lưới đầy đủ, ~2 phút
    python scripts/mo_phong_eec.py --lap 15 --nhanh     # bản nhanh để kiểm

Mục đích: tách sai số của **công thức** khỏi sai số của **bộ phát hiện**, điều
không làm được trên dữ liệu thật vì hai thứ luôn đi cùng nhau.

Thiết kế
--------
* Số nguồn mỗi nhận định rút theo phân bố thật của đợt ``--dot`` (chỉ nhận định
  từ 2 nguồn trở lên).
* Cấu trúc cụm sinh bằng quá trình nhà hàng Trung Hoa (CRP) với ``--alpha`` hiệu
  chỉnh sao cho khoảng 79% nhận định hai nguồn chỉ tương đương một nguồn — đúng
  tỷ lệ quan sát trên nhãn người (mục 6.4.1).
* Mỗi cặp nguồn được bộ phát hiện giả lập quan sát với (độ nhạy, độ đặc hiệu)
  cho trước; EEC tính trên đồ thị DỰ ĐOÁN rồi so với số cụm THẬT.
* Chỉ số: MAE so với dự đoán hằng số (trung vị số cụm thật) — baseline ở 6.4.1.

Lưu ý khi đọc kết quả: mỗi ô là trung bình của ``--lap`` lần lặp nên còn nhiễu
Monte Carlo; vị trí đường hoà chỉ chính xác khoảng ±0,05 theo trục độ nhạy.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

GOC = Path(__file__).resolve().parents[1]


def phan_bo_so_nguon(dot: str) -> tuple[np.ndarray, np.ndarray]:
    """Phân bố số nguồn của các nhận định có từ 2 nguồn trở lên."""
    import gc

    dem: Counter = Counter()
    td = GOC / f"ket_qua/hang_loat/{dot}/tien_do.jsonl"
    for dong in td.read_text(encoding="utf-8").splitlines():
        if not dong.strip():
            continue
        r = json.loads(dong)
        if r.get("trang_thai") != "xong":
            continue
        state = json.loads((GOC / f"runs/{r['run_id']}.json").read_text(encoding="utf-8"))["state"]
        nguon = defaultdict(set)
        for e in state.get("evidence") or []:
            nguon[e["claim_id"]].add(e["source_id"])
        for s in nguon.values():
            if len(s) >= 2:
                dem[len(s)] += 1
        del state
        gc.collect()
    kich = np.array(sorted(dem))
    tron = np.array([dem[k] for k in kich], float)
    return kich, tron / tron.sum()


def crp(k: int, alpha: float, rng) -> list[int]:
    lab = [0]
    for i in range(1, k):
        c = Counter(lab)
        tong = i + alpha
        keys = sorted(c)
        p = [c[j] / tong for j in keys] + [alpha / tong]
        lab.append(int(rng.choice(keys + [max(keys) + 1], p=p)))
    return lab


def eec_theo_cum(k: int, W: dict) -> float:
    par = list(range(k))

    def tim(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for (i, j), w in W.items():
        if w:
            par[tim(i)] = tim(j)
    cum = defaultdict(list)
    for i in range(k):
        cum[tim(i)].append(i)
    tong = 0.0
    for mem in cum.values():
        n = len(mem)
        if n == 1:
            tong += 1
            continue
        wbar = float(np.mean([W.get((min(a, b), max(a, b)), 0.0) for a, b in itertools.combinations(mem, 2)]))
        tong += n / (1 + (n - 1) * wbar)
    return tong


def kish_toan_cuc(k: int, W: dict) -> float:
    if k < 2:
        return float(k)
    wbar = float(np.mean([W.get((i, j), 0.0) for i, j in itertools.combinations(range(k), 2)]))
    return k / (1 + (k - 1) * wbar)


def mot_mau(n_claims: int, se: float, sp: float, kich, tron, alpha, rng):
    that, du_doan, toan_cuc = [], [], []
    for _ in range(n_claims):
        k = int(rng.choice(kich, p=tron))
        lab = crp(k, alpha, rng)
        Wt = {(i, j): float(lab[i] == lab[j]) for i, j in itertools.combinations(range(k), 2)}
        Wp = {ij: float(rng.random() < (se if w else 1 - sp)) for ij, w in Wt.items()}
        that.append(len(set(lab)))
        du_doan.append(eec_theo_cum(k, Wp))
        toan_cuc.append(kish_toan_cuc(k, Wt))
    return np.array(that, float), np.array(du_doan), np.array(toan_cuc)


def _ten(p: Path) -> str:
    """Đường dẫn gọn khi nằm trong repo, đầy đủ khi nằm ngoài (tránh ValueError)."""
    try:
        return p.relative_to(GOC).as_posix()
    except ValueError:
        return str(p)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dot", default="phat_lai50")
    ap.add_argument("--alpha", type=float, default=0.27, help="tham số CRP (0,27 → ~79% nhận định 2 nguồn là 1 cụm)")
    ap.add_argument("--lap", type=int, default=60, help="số lần lặp mỗi ô lưới")
    ap.add_argument("--moi-lap", type=int, default=100, help="số nhận định mỗi lần lặp")
    ap.add_argument("--nhanh", action="store_true", help="lưới thưa 4×4 thay vì 7×7")
    ap.add_argument("--seed", type=int, default=20261119)
    ap.add_argument("--ra", default="ket_qua/tn2/mo_phong_eec_luoi.csv")
    ap.add_argument("--hinh", default="mo_phong_eec_yeu_cau.png")
    args = ap.parse_args()

    rng = np.random.default_rng(args.seed)
    kich, tron = phan_bo_so_nguon(args.dot)
    print("phân bố số nguồn:", {int(k): round(float(p), 3) for k, p in zip(kich[:6], tron[:6])}, "…")

    that, du_doan, toan_cuc = mot_mau(2000, 1.0, 1.0, kich, tron, args.alpha, rng)
    hang = float(np.median(that))
    print("\nBảng 4.3 — đồ thị ĐÚNG:")
    print(f"  EEC theo cụm            MAE {np.abs(du_doan - that).mean():.3f}")
    print(f"  Kish toàn cục           MAE {np.abs(toan_cuc - that).mean():.3f}")
    print(f"  Dự đoán hằng số ({hang:.0f})      MAE {np.abs(hang - that).mean():.3f}")

    muc = (0.4, 0.6, 0.8, 0.95) if args.nhanh else (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)
    luoi = []
    for se in muc:
        for sp in muc:
            d = []
            for _ in range(args.lap):
                t_, p_, _ = mot_mau(args.moi_lap, se, sp, kich, tron, args.alpha, rng)
                d.append(float(np.abs(p_ - t_).mean() - np.abs(np.median(t_) - t_).mean()))
            luoi.append((se, sp, float(np.mean(d)), float(np.mean(np.array(d) < 0))))
        print(f"  nhạy {se}: " + " ".join(f"{x[2]:+.2f}" for x in luoi[-len(muc):]))

    ra = GOC / args.ra
    ra.parent.mkdir(parents=True, exist_ok=True)
    with ra.open("w", encoding="utf-8-sig", newline="") as f:
        f.write("nhay,dac_hieu,mae_chenh,ty_le_thang\n")
        for se, sp, m, w in luoi:
            f.write(f"{se},{sp},{m},{w}\n")
    print("Ghi:", _ten(ra))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("Không có matplotlib — bỏ qua hình.")
        return 0
    Z = np.array([[next(m for s2, p2, m, _ in luoi if s2 == se and p2 == sp) for sp in muc] for se in muc])
    X, Y = np.meshgrid(np.array(muc), np.array(muc))
    fig, ax = plt.subplots(figsize=(5.4, 4.2))
    vmax = float(np.abs(Z).max())
    im = ax.pcolormesh(X, Y, Z, cmap="RdBu_r", vmin=-vmax, vmax=vmax, shading="nearest")
    ax.contour(X, Y, Z, levels=[0.0], colors="k", linewidths=1.4)
    for i, r_ in enumerate(muc):
        for j, c_ in enumerate(muc):
            ax.text(c_, r_, f"{Z[i, j]:+.2f}", ha="center", va="center", fontsize=6,
                    color="white" if abs(Z[i, j]) > 0.22 else "0.15")
    # Điểm vận hành hiện tại kèm hộp bất định Wilson 95% (độ đặc hiệu 11/26, độ nhạy 94/154)
    from matplotlib.patches import Rectangle
    ax.add_patch(Rectangle((0.255, 0.532), 0.611 - 0.255, 0.684 - 0.532, fill=False,
                           ec="#C0392B", lw=1.2, ls="--", zorder=4))
    ax.plot([0.423], [0.610], marker="o", ms=9, mfc="none", mec="#C0392B", mew=2, zorder=5)
    ax.set_xlabel("Độ đặc hiệu của bộ phát hiện phụ thuộc")
    ax.set_ylabel("Độ nhạy của bộ phát hiện phụ thuộc")
    ax.set_title("Đường đen: EEC hoà với dự đoán hằng số", loc="left")
    cb = fig.colorbar(im, ax=ax, pad=0.02)
    cb.set_label("MAE(EEC) − MAE(hằng số);  âm = EEC tốt hơn")
    fig.tight_layout()
    fig.savefig(GOC / args.hinh, dpi=300)
    print("Ghi:", args.hinh)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
