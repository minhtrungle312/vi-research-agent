"""TN1 — chấm OFFLINE: so 3 điều kiện văn bản (lỗi / khôi phục / tải lại).

    python scripts/tn1_danh_gia.py --ten tn1_tai_lai
Ghi ket_qua/tn1/<ten>/ket_qua.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

TEN = {"so_bang_chung": "Bằng chứng giữ lại / nguồn", "so_nhan_dinh": "Nhận định / nguồn",
       "so_trich_dan_loai": "Trích dẫn bị loại (không nguyên văn) / nguồn", "so_trich_dan_con_loi": "Trích dẫn còn chữ lỗi / nguồn"}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", default="tn1_tai_lai")
    ap.add_argument("--bootstrap", type=int, default=2000)
    a = ap.parse_args(argv)
    from vi_research_agent.danh_gia.tn1 import CHI_SO, tong_hop

    thu = ROOT / "ket_qua" / "tn1" / a.ten
    bg = [json.loads(l) for l in (thu / "tien_do.jsonl").read_text(encoding="utf-8").split("\n") if l.strip()]
    kq = tong_hop(bg, B=a.bootstrap)
    print(f"Nguồn đủ 3 điều kiện: {kq['so_nguon_du_3_dieu_kien']}")
    if not kq["so_nguon_du_3_dieu_kien"]:
        return 1
    DIEU_KIEN = kq["dieu_kien"]
    print(f"{'':<46}" + "".join(f"{d:>15}" for d in DIEU_KIEN))
    for cs in CHI_SO:
        print(f"{TEN[cs]:<46}" + "".join(f"{kq[cs][d]:>15.2f}" for d in DIEU_KIEN))
    print(f"{'Tỷ lệ trích dẫn bị loại':<46}" + "".join(f"{kq['ty_le_trich_dan_bi_loai'][d]:>14.1%} " for d in DIEU_KIEN))
    print("\nHiệu ghép cặp (KTC 95% bootstrap theo nguồn):")
    for cs in CHI_SO:
        for cap in [k for k in kq[cs] if "-" in k and k != "tong"]:
            x = kq[cs][cap]
            print(f"  {TEN[cs]:<46} {cap:<24} {x['hieu']:+.2f}  [{x['ktc'][0]:+.2f}; {x['ktc'][1]:+.2f}]")
    (thu / "ket_qua.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
