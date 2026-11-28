"""Đối chiếu điểm người (phiếu Excel) với điểm mô hình chấm — chạy OFFLINE.

    python scripts/cham_dich_doi_chieu.py
Ghi ket_qua/cham_dich/doi_chieu.json.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--phieu", default="data/nhan/cham_dich_nguoi.xlsx")
    ap.add_argument("--mau", default="data/nhan/cham_dich_mau.json")
    a = ap.parse_args(argv)
    from openpyxl import load_workbook

    from vi_research_agent.danh_gia.cham_dich import doi_chieu

    items = json.loads((ROOT / a.mau).read_text(encoding="utf-8"))["items"]
    nguon = {it["ma"]: it["nguon_mau"] for it in items}
    ws = load_workbook(ROOT / a.phieu, read_only=True, data_only=True)["Cham_dich"]
    rows = list(ws.iter_rows(values_only=True)); hd = [str(h or "") for h in rows[0]]
    cot = lambda s: next(i for i, h in enumerate(hd) if h.startswith(s))
    im, idn, itn, il = cot("Mã"), cot("ĐÚNG NGHĨA"), cot("TỰ NHIÊN"), cot("LỖI CHÍNH")
    nguoi, thieu = {}, []
    for r in rows[1:]:
        if r[idn] in (None, "") or r[itn] in (None, ""):
            thieu.append(r[im]); continue
        nguoi[r[im]] = dict(dung_nghia=int(r[idn]), tu_nhien=int(r[itn]), loi=str(r[il] or "khac"))
    if thieu:
        print(f"Chưa chấm {len(thieu)} mục: {thieu[:10]}")
    so = ROOT / "ket_qua/cham_dich/mo_hinh.jsonl"
    if not so.exists():
        print("Chưa có điểm mô hình. Chạy: python scripts/cham_dich_mo_hinh.py"); return 1
    mh = {d["ma"]: d for d in (json.loads(l) for l in so.read_text(encoding="utf-8").split("\n") if l.strip())}
    kq = doi_chieu(nguoi, mh, nguon)
    for tc, ten in (("dung_nghia", "Đúng nghĩa"), ("tu_nhien", "Tự nhiên")):
        x = kq[tc]
        print(f"{ten}: Spearman {x['spearman']:.2f} {x['spearman_ktc']}, κ bậc hai {x['kappa_bac_hai']:.2f}, trùng {x['trung_khop']:.0%}, "
              f"lệch ≤1 {x['lech_toi_da_1']:.0%}; TB người {x['tb_nguoi']:.2f}, mô hình {x['tb_mo_hinh']:.2f}")
    print("Lỗi đáng kể (đúng nghĩa ≤ 3):", kq["phat_hien_loi_dang_ke"], "| theo nguồn mẫu:", kq["theo_nguon_mau"], "| nhãn lỗi trùng:", kq["loi_trung"])
    (ROOT / "ket_qua/cham_dich/doi_chieu.json").write_text(json.dumps(kq, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
