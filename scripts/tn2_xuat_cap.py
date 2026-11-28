"""TN2 bước 1 — xuất cặp nguồn để gán nhãn D0–D4 (gán mù, không kèm điểm).

Đầu vào là các lần chạy đã lưu (``runs/<id>.json``); mọi đặc trưng tính từ dữ
liệu đã lưu, không gọi mạng, không cần GPU.

Cách dùng (từ gốc repo):
    python scripts/tn2_xuat_cap.py --tat-ca --so-cap 100            # đợt gán thử
    python scripts/tn2_xuat_cap.py --tat-ca --so-cap 400 --bo-qua data/eval/tn2/cap_dot1.csv \
        --ra data/eval/tn2/cap_dot2.csv
    python scripts/tn2_xuat_cap.py 20261017T133546Z-b5f50f26 20261017T090829Z-d6545421

Ra hai tệp: <ra>.csv (mở bằng Excel, điền cột ``nhan``; cặp ``gan_doi=1`` thì
người thứ hai điền ``nhan_2``) và <ra>.dac_trung.json (điểm các phương pháp —
KHÔNG mở khi đang gán nhãn).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

from vi_research_agent.danh_gia.tn2 import cap_tu_run, chon_mau, xuat_tep  # noqa: E402


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_id", nargs="*")
    ap.add_argument("--tat-ca", action="store_true", help="mọi runs/*.json (bỏ runs/do_dang)")
    ap.add_argument("--so-cap", type=int, default=400)
    ap.add_argument("--ty-le-xuyen-ngu", type=float, default=0.3)
    ap.add_argument("--ty-le-gan-doi", type=float, default=0.3)
    ap.add_argument("--nguong-chu-de", type=float, default=0.6,
                    help="cosine tối thiểu để lấy cặp khác nhận định (nhóm cung_chu_de)")
    ap.add_argument("--bo-qua", nargs="*", default=[], help="CSV đã xuất trước — bỏ các cặp đã có")
    ap.add_argument("--ra", default=str(GOC / "data/eval/tn2/cap_gan_nhan.csv"))
    ap.add_argument("--ghi-de", action="store_true")
    ap.add_argument("--seed", type=int, default=7)
    a = ap.parse_args(argv)

    if a.tat_ca:
        runs = sorted((GOC / "runs").glob("*.json"))
    else:
        runs = [GOC / "runs" / f"{r}.json" for r in a.run_id]
    runs = [p for p in runs if p.exists()]
    if not runs:
        print("Không có lần chạy nào — truyền run_id hoặc --tat-ca.")
        return 1
    ra = Path(a.ra)
    if ra.exists() and not a.ghi_de:
        print(f"{ra} đã tồn tại (có thể đã có nhãn). Đổi --ra hoặc thêm --ghi-de.")
        return 1

    da_co: set[str] = set()
    for p in a.bo_qua:
        with open(p, encoding="utf-8-sig", newline="") as f:
            da_co |= {r["cap_id"] for r in csv.DictReader(f)}

    # Một truy vấn chạy nhiều lần (ghi + phát lại) → mỗi truy vấn lấy MỘT lần
    # chạy, kẻo cùng một cặp nguồn xuất hiện hai lần dưới hai id. Ưu tiên lần
    # ghi snapshot (lần thu nguồn đầy đủ; phát lại có thể thiếu nguồn), rồi
    # mới tới lần mới nhất.
    moi_nhat: dict[str, Path] = {}
    hang: dict[str, tuple] = {}
    for p in runs:
        run = json.loads(p.read_text(encoding="utf-8"))
        q = (run["state"].get("plan") or {}).get("original_query", p.stem)
        q = " ".join(q.lower().split())
        che_do = ((run.get("config_snapshot") or {}).get("snapshot") or {}).get("che_do")
        k = (che_do == "ghi", p.stem)
        if q not in hang or k > hang[q]:
            hang[q], moi_nhat[q] = k, p
    ds = []
    for p in sorted(moi_nhat.values()):
        cap = [c for c in cap_tu_run(p, nguong_chu_de=a.nguong_chu_de) if c.cap_id not in da_co]
        print(f"  {p.stem}: {len(cap)} cặp ứng viên")
        ds += cap
    mau, gan_doi = chon_mau(ds, a.so_cap, ty_le_xuyen_ngu=a.ty_le_xuyen_ngu,
                            ty_le_gan_doi=a.ty_le_gan_doi, seed=a.seed)
    xuat_tep(mau, gan_doi, ra, ra.with_suffix(".dac_trung.json"))
    print(f"Đã xuất {len(mau)} cặp từ {len(moi_nhat)} truy vấn → {ra}")
    print("  nhóm:", dict(Counter(c.nhom for c in mau)),
          "| xuyên ngữ:", sum(c.xuyen_ngu for c in mau), "| gán đôi:", len(gan_doi))
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
