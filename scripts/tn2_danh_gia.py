"""TN2 bước 2 — đánh giá các bộ phát hiện phụ thuộc trên cặp đã gán nhãn.

Chia dev/test THEO TRUY VẤN (tất định), hiệu chỉnh ngưỡng của từng phương pháp
trên dev, báo precision/recall/F1 trên test — tổng, cùng ngôn ngữ, xuyên ngữ —
kèm khoảng tin cậy 95% bootstrap, và κ giữa hai người gán.

Cách dùng (từ gốc repo):
    python scripts/tn2_danh_gia.py data/eval/tn2/cap_gan_nhan.csv
    python scripts/tn2_danh_gia.py dot1.csv dot2.csv --nguong-nhan D3 --ty-le-dev 0.4
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

from vi_research_agent.danh_gia.tn2 import danh_gia, doc_nhan, so_sanh_eec  # noqa: E402

TEN = {
    "B0": "B0 — mọi cặp độc lập",
    "B0p": "B0′ — mọi cặp phụ thuộc",
    "B1": "B1 — trùng URL / băm",
    "B2": "B2 — MinHash",
    "B3": "B3 — một ngưỡng cosine",
    "B5": "B5 — đề xuất (tín hiệu + 2 ngưỡng)",
}


def _o(h: dict) -> str:
    lo, hi = h["f1_ci95"]
    return f"{h['f1']:.2f} [{lo:.2f}–{hi:.2f}] (n={h['n']})"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv", nargs="+")
    ap.add_argument("--nguong-nhan", default="D2", choices=["D1", "D2", "D3", "D4"])
    ap.add_argument("--ty-le-dev", type=float, default=0.4)
    ap.add_argument("--chon-theo", default="mcc", choices=["f1", "mcc", "bal_acc"],
                    help="tiêu chí chọn tham số trên dev (mặc định MCC: bền khi lớp phụ thuộc chiếm đa số)")
    ap.add_argument("--ra", default=None, help="tệp JSON kết quả (mặc định cạnh CSV đầu tiên)")
    ap.add_argument("--chi-test", action="store_true",
                    help="phần so sánh EEC chỉ tính trên nhận định của tập test, kèm baseline hằng số và "
                         "bootstrap ghép cặp — đúng cách tính của Bảng 6.9 (D2+) và Bảng 6.8 (--nguong-nhan D3)")
    ap.add_argument("--dac-trung", nargs="*", default=None,
                    help="tệp .dac_trung.json (mặc định: cạnh từng CSV; phiếu Excel phat_lai50 → "
                         "data/nhan/tn2_phat_lai50.dac_trung.json)")
    a = ap.parse_args(argv)

    nhan = doc_nhan([Path(p) for p in a.csv])
    dac_trung: dict = {}
    if a.dac_trung is not None:
        tep_dt = [Path(x) for x in a.dac_trung]
    else:
        tep_dt = [GOC / "data/nhan/tn2_phat_lai50.dac_trung.json" if Path(p).suffix.lower() == ".xlsx"
                  else Path(p).with_suffix(".dac_trung.json") for p in a.csv]
    for dt in tep_dt:
        if not dt.exists():
            print(f"Thiếu {dt} (tệp đặc trưng xuất kèm CSV).")
            return 1
        dac_trung |= json.loads(dt.read_text(encoding="utf-8"))
    kq = danh_gia(nhan, dac_trung, nguong_nhan=a.nguong_nhan, ty_le_dev=a.ty_le_dev, chon_theo=a.chon_theo)
    runs = sorted({GOC / "runs" / f"{d['run_id']}.json" for d in dac_trung.values()})
    kq["so_sanh_eec"] = so_sanh_eec([p for p in runs if p.exists()], nhan, dac_trung, a.nguong_nhan)

    if a.chi_test:
        # Nhận định "của tập test": mọi cặp nguồn đã gán nhãn của nó đều thuộc tập test.
        tap_theo_run: dict[tuple[str, str], set[str]] = {}
        for cid, d in dac_trung.items():
            if cid in nhan and nhan[cid].get("nhan"):
                tap_theo_run.setdefault((d["run_id"], d["truy_van"]), set()).add(d.get("tap") or "dev")
        test_tv = {k for k, v in tap_theo_run.items() if v == {"test"}}
        run_tv = {d["run_id"]: d["truy_van"] for d in dac_trung.values()}
        kq["so_sanh_eec"] = [x for x in kq["so_sanh_eec"] if (x["run_id"], run_tv.get(x["run_id"])) in test_tv]
        kq["chi_test"] = True
        S = kq["so_sanh_eec"]
        if S:
            that = [x["eec_that"] for x in S]
            hang = sorted(that)[len(that) // 2]          # dự đoán hằng số = trung vị
            cot = {"dự đoán hằng số (%g)" % hang: [hang] * len(S),
                   "EEC của run": [x["eec_run"] for x in S],
                   "số nguồn thô": [x["so_nguon"] for x in S],
                   "Vendi": [x["vendi"] for x in S]}
            mae = {k: sum(abs((v or 0) - t) for v, t in zip(c, that)) / len(S) for k, c in cot.items()}
            import random
            # Hạt giống cố định: mọi lần chạy cho cùng khoảng tin cậy (các bảng trong luận văn
            # lấy từ chính lệnh này, 21/11/2026).
            rng = random.Random(20261119)
            print(f"\nSo sánh EEC trên {len(S)} nhận định TẬP TEST (ngưỡng nhãn {a.nguong_nhan}+):")
            idx = [[rng.randrange(len(S)) for _ in S] for _ in range(2000)]
            for k, c in cot.items():
                sai = [abs((v or 0) - t) for v, t in zip(c, that)]
                bt = sorted(sum(sai[i] for i in mau) / len(mau) for mau in idx)
                print(f"  MAE — {k:26s} {mae[k]:.3f}  [{bt[49]:.2f}; {bt[1949]:.2f}]")
            kq["mae_test"] = {k: [round(mae[k], 3)] for k in mae}
            rng = random.Random(20261119)
            d_eec = [abs((x["eec_run"] or 0) - t) - abs(hang - t) for x, t in zip(S, that)]
            boot = sorted(sum(rng.choice(d_eec) for _ in d_eec) / len(d_eec) for _ in range(2000))
            print(f"  EEC trừ hằng số: {sum(d_eec)/len(d_eec):+.3f} "
                  f"[{boot[int(0.025 * len(boot))]:+.3f}; {boot[int(0.975 * len(boot)) - 1]:+.3f}] (bootstrap 2.000 lần)")

    ra = Path(a.ra) if a.ra else Path(a.csv[0]).with_suffix(".ket_qua.json")
    ra.write_text(json.dumps(kq, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Cặp có nhãn: {kq['so_cap']} (dev {kq['dev']} / test {kq['test']}; "
          f"{kq['so_truy_van_dev']} / {kq['so_truy_van_test']} truy vấn) — phụ thuộc khi nhãn ≥ {a.nguong_nhan}")
    if kq["ty_le_duong_test"] is not None:
        print(f"Tỷ lệ cặp phụ thuộc trong test: {kq['ty_le_duong_test']:.0%}")
    print()
    print(f"| Phương pháp | Tham số (chọn trên dev theo {a.chon_theo}) | F1 test — tổng | cùng ngôn ngữ | xuyên ngữ | MCC test | F1 lớp độc lập |")
    print("|---|---|---|---|---|---|---|")
    for k, h in kq["phuong_phap"].items():
        ts = ", ".join(f"{a_}={v:g}" for a_, v in h["tham_so"].items()) or "—"
        print(f"| {TEN[k]} | {ts} | {_o(h['tong'])} | {_o(h['cung_ngon_ngu'])} | {_o(h['xuyen_ngu'])} "
              f"| {h['tong']['mcc']:.2f} | {h['tong']['f1_doc_lap']:.2f} |")
    k = kq["kappa"]
    if k["so_cap_gan_doi"]:
        f = lambda x: "—" if x is None else f"{x:.2f}"  # noqa: E731
        print(f"\nκ hai người gán ({k['so_cap_gan_doi']} cặp): nhị phân {f(k['nhi_phan'])}, "
              f"D0–D4 trọng số bậc hai {f(k['bac_hai_D0_D4'])}")
    kg = kq.get("kappa_nguoi2_goi_y") or {}
    if kg.get("so_cap"):
        f = lambda x: "—" if x is None else f"{x:.2f}"  # noqa: E731
        print(f"κ người 2 với gợi ý mô hình ({kg['so_cap']} cặp): nhị phân {f(kg['nhi_phan'])}, "
              f"D0–D4 bậc hai {f(kg['bac_hai_D0_D4'])}")
    ss = kq["so_sanh_eec"]
    if ss:
        import statistics as s
        mae = lambda key: s.mean(abs((r[key] or 0) - r["eec_that"]) for r in ss)  # noqa: E731
        print(f"\nEEC trên {len(ss)} nhận định có đủ nhãn — MAE so với EEC thật: "
              f"số nguồn thô {mae('so_nguon'):.2f}, Vendi {mae('vendi'):.2f}, EEC của run {mae('eec_run'):.2f}")
    print(f"\nĐã ghi {ra}")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
