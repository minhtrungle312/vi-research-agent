"""Dựng mẫu TN3 "tin giả có thật" từ phiếu đã duyệt (data/eval/tn3_duyet_tin_gia.xlsx).

    python scripts/tn3_tao_mau_tin_gia.py                 # in thống kê + ghi data/eval/tn3_mau_tin_gia.json
    python scripts/tn3_tao_mau_tin_gia.py --kiem-tra      # chỉ in thống kê

Giữ dòng DUYỆT = "giu"; nhãn từ NHÃN CHỐT (sai → Refuted, dung → Supported);
nhận định từ cột SỬA NHẬN ĐỊNH nếu có. Mỗi khoa_chu_de chỉ giữ MỘT dòng mỗi
phía. Hai lớp được cân bằng (cắt lớp đông hơn, seed cố định) và xếp xen kẽ để
mọi phần đầu của mẫu đều cân bằng — cùng quy ước với tn3_mau_vifactcheck.json.

Chạy TN3:  python scripts/tn3_chay.py --mau data/eval/tn3_mau_tin_gia.json --ten tn3_tin_gia --gioi-han 20
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def doc_phieu(path: Path) -> list[dict]:
    from openpyxl import load_workbook

    ws = load_workbook(path, read_only=True, data_only=True)["Can_duyet"]
    rows = list(ws.iter_rows(values_only=True))
    hd = [str(c or "").strip() for c in rows[0]]
    return [dict(zip(hd, r)) for r in rows[1:] if any(v not in (None, "") for v in r)]


def chon(dong: list[dict], seed: int = 20261114) -> tuple[list[dict], dict]:
    tk = Counter()
    giu: dict[str, list[dict]] = {"Supported": [], "Refuted": []}
    da_khoa: set = set()
    for d in dong:
        if str(d.get("DUYỆT") or "").strip().lower() != "giu":
            tk["khong_giu"] += 1
            continue
        nhan = str(d.get("NHÃN CHỐT") or "").strip().lower()
        if nhan not in ("sai", "dung"):
            tk["thieu_nhan"] += 1
            continue
        lop = "Refuted" if nhan == "sai" else "Supported"
        khoa = (lop, str(d.get("khoa_chu_de") or "").strip() or d["ma"])
        if khoa in da_khoa:
            tk["trung_chu_de"] += 1
            continue
        da_khoa.add(khoa)
        claim = str(d.get("SỬA NHẬN ĐỊNH (nếu cần)") or "").strip() or str(d.get("nhan_dinh") or "").strip()
        giu[lop].append(dict(id=f"TG-{d['ma']}", claim=claim, nhan=lop, url_goc="", bang_chung_vang="",
                             nguon_du_lieu="ReINTEL (VLSP 2020)", ngay_dang=d.get("ngay_dang") or "",
                             khoa_chu_de=khoa[1], loai=d.get("loai") or "", nhan_reintel=d.get("nhan_reintel") or ""))
    rnd = random.Random(seed)
    for v in giu.values():
        rnd.shuffle(v)
    n = min(len(giu["Supported"]), len(giu["Refuted"]))
    tk.update(giu_supported=len(giu["Supported"]), giu_refuted=len(giu["Refuted"]), moi_lop=n)
    items = []
    for i in range(n):
        for lop in ("Supported", "Refuted"):
            it = giu[lop][i]
            it["thu_tu"] = len(items) + 1
            items.append(it)
    return items, dict(tk)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--phieu", default="data/eval/tn3_duyet_tin_gia.xlsx")
    ap.add_argument("--ra", default="data/eval/tn3_mau_tin_gia.json")
    ap.add_argument("--kiem-tra", action="store_true")
    a = ap.parse_args(argv)
    items, tk = chon(doc_phieu(ROOT / a.phieu))
    print("Thống kê:", tk)
    if tk.get("moi_lop", 0) < 40:
        print("CẢNH BÁO: dưới 40 nhận định mỗi lớp — khoảng tin cậy của AUC sẽ rất rộng.")
    if a.kiem_tra or not items:
        return 0 if items else 1
    (ROOT / a.ra).write_text(json.dumps(dict(
        mo_ta="Mẫu TN3 tin giả có thật (14/11/2026): nhận định trích từ bài ReINTEL (VLSP 2020, Facebook quý 1–2/2020), "
              "đã người duyệt; Refuted = tin sai đã bị bác bỏ, Supported = tin đúng cùng thời kỳ. Xen kẽ hai lớp.",
        mien_vifactcheck=[], items=items), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Đã ghi {a.ra}: {len(items)} nhận định ({tk['moi_lop']} mỗi lớp).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
