"""TN3 — chấm OFFLINE (không gọi API): EEC có dự báo Supported/Refuted tốt hơn số nguồn thô?

    python scripts/tn3_danh_gia.py --ten tn3_chinh
    python scripts/tn3_danh_gia.py --ten tn3_chinh --theta 0.6     # sau khi hiệu chuẩn θ trên tn2_dev

Ghi ket_qua/tn3/<ten>/dac_trung.csv và ket_qua.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

DU_DOAN = [
    ("n_ung_ho", "Số nguồn ủng hộ (thô)"),
    ("eec_ung_ho", "EEC của nguồn ủng hộ"),
    ("diem_n", "Ủng hộ − bác bỏ (số nguồn thô)"),
    ("diem_eec", "Ủng hộ − bác bỏ (EEC)"),
]
CAP = [("eec_ung_ho", "n_ung_ho"), ("diem_eec", "diem_n")]


def bang(df, B: int) -> dict:
    from vi_research_agent.danh_gia.tn3 import bootstrap_auc

    ra = {}
    for c, _ in DU_DOAN:
        ra[c] = bootstrap_auc(df, c, B=B)
    for a, b in CAP:
        ra[f"{a}-{b}"] = bootstrap_auc(df, a, b, B=B)
    return ra


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", default="tn3_chinh")
    ap.add_argument("--mau", default="data/eval/tn3_mau_vifactcheck.json")
    ap.add_argument("--theta", type=float, default=None, help="ghi đè evidence_metrics.edge_threshold")
    ap.add_argument("--bootstrap", type=int, default=2000)
    a = ap.parse_args(argv)

    import logging

    import numpy as np
    import pandas as pd

    logging.disable(logging.WARNING)
    from vi_research_agent.config import load_config
    from vi_research_agent.danh_gia.tn3 import dac_trung, doc_mau, ece_hieu_chinh

    cfg = load_config()
    theta = cfg.evidence_metrics.edge_threshold if a.theta is None else a.theta
    thu = ROOT / "ket_qua" / "tn3" / a.ten
    mau = {it["id"]: it for it in doc_mau(ROOT / a.mau)["items"]}
    rows = []
    for p in sorted((thu / "ban_ghi").glob("*.json")):
        rec = json.loads(p.read_text(encoding="utf-8"))
        it = mau.get(rec["id"], {})
        d = dac_trung(rec, cfg.evidence_merging, formula=cfg.evidence_metrics.formula, edge_threshold=theta,
                      bang_chung_vang=it.get("bang_chung_vang"))
        d["thu_tu"] = it.get("thu_tu", 0)
        rows.append(d)
    if not rows:
        print("Chưa có bản ghi nào trong", thu / "ban_ghi")
        return 1
    df = pd.DataFrame(rows).sort_values("thu_tu")
    # Chia đôi theo CẶP (S,R) liên tiếp trong mẫu → hai nửa đều cân bằng lớp.
    df["nua"] = np.where(((df.thu_tu - 1) // 2) % 2 == 0, "A", "B")
    df.to_csv(thu / "dac_trung.csv", index=False, encoding="utf-8-sig")

    print(f"TN3 '{a.ten}': {len(df)} nhận định ({int(df.y.sum())} Supported / {int((1 - df.y).sum())} Refuted), θ = {theta}")
    tom = df.groupby("nhan")[["so_nguon", "n_ung_ho", "n_bac_bo", "eec_ung_ho", "eec_bac_bo"]].mean().round(2)
    print(tom.to_string())
    print(f"Có ≥ 2 nguồn ủng hộ: {int((df.n_ung_ho >= 2).sum())} | có bản sao bài gốc (rò rỉ): {int(df.co_ban_sao_bai_goc.sum())} | "
          f"trích dẫn không khớp: {int(df.trich_khong_khop.sum())}")

    ket = {"theta": theta, "n": len(df)}
    tap = [("tat_ca", df), ("bo_ban_sao_goc", df[~df.co_ban_sao_bai_goc]), ("n_ung_ho_ge2", df[df.n_ung_ho >= 2])]
    for ten_tap, d in tap:
        if d.y.nunique() < 2:
            continue
        r = bang(d, a.bootstrap)
        ket[ten_tap] = {k: {kk: (list(vv) if isinstance(vv, tuple) else vv) for kk, vv in v.items()} for k, v in r.items()}
        print(f"\n== {ten_tap} (n = {len(d)}) ==")
        for c, nhan in DU_DOAN:
            x = r[c]
            print(f"  AUC {nhan:<34} {x['auc']:.3f}  [{x['ktc'][0]:.3f}; {x['ktc'][1]:.3f}]")
        for c1, c2 in CAP:
            x = r[f"{c1}-{c2}"]
            print(f"  Δ AUC {c1} − {c2}: {x['hieu']:+.3f}  [{x['ktc_hieu'][0]:+.3f}; {x['ktc_hieu'][1]:+.3f}]  (P(Δ ≤ 0) = {x['p_mot_phia']:.3f})")
    ket["hieu_chinh"] = {}
    print("\n== Hiệu chỉnh độ tin cậy (logistic khớp trên nửa A, đo trên nửa B) ==")
    for c, nhan in DU_DOAN:
        e = ece_hieu_chinh(df, c)
        ket["hieu_chinh"][c] = e
        print(f"  {nhan:<34} ECE {e['ece']:.3f} | Brier {e['brier']:.3f}")
    (thu / "ket_qua.json").write_text(json.dumps(ket, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
