"""Ghi bảng phân loại domain ĐÃ DUYỆT vào config/default.yaml (report.domain_categories).

    python scripts/ap_phan_loai_domain.py              # xem trước khối YAML, không ghi
    python scripts/ap_phan_loai_domain.py --ghi        # ghi vào config/default.yaml

Đầu vào: data/phan_loai_domain/de_xuat_top300.csv. Cột ``sua_thanh`` (nếu điền)
thắng ``de_xuat``; điền ``bo`` để domain hiện "chưa phân loại". ``khong_ro`` cũng
không được ghi. Ngoài danh sách domain còn có HẬU TỐ cho nguồn nhà nước (gov.vn,
chinhphu.vn…) để phủ cả domain chưa gặp. Nhãn CHỈ để hiển thị (xem config.py).
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
NHAN = {
    "chinh_thuc": "nguồn chính thức",
    "to_chuc_quoc_te": "tổ chức quốc tế",
    "bao_chi": "báo chí",
    "tap_chi_nganh": "tạp chí chuyên ngành",
    "csdl_phap_luat": "CSDL văn bản pháp luật",
    "hoc_thuat": "học thuật",
    "tu_van": "công ty luật / tư vấn",
    "doanh_nghiep": "doanh nghiệp / blog",
}
HAU_TO = {"chinh_thuc": ["gov.vn", "chinhphu.vn", "quochoi.vn", "dcs.vn", "dangcongsan.vn", "gov", "europa.eu"]}


def khoi_yaml(csv_path: Path) -> tuple[str, dict]:
    nhom: dict[str, list[str]] = {k: list(HAU_TO.get(k, [])) for k in NHAN}
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            k = (r.get("sua_thanh") or "").strip() or r["de_xuat"].strip()
            if k not in NHAN:
                continue
            d = r["domain"].strip().lower()
            if not any(d == h or d.endswith("." + h) for h in nhom[k]):
                nhom[k].append(d)
    dong = ["  domain_categories:"]
    for k, ds in nhom.items():
        if ds:
            dong += [f"    {k}:", f'      nhan: "{NHAN[k]}"', "      domains: [" + ", ".join(ds) + "]"]
    return "\n".join(dong) + "\n", {k: len(v) for k, v in nhom.items()}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default=str(GOC / "data/phan_loai_domain/de_xuat_top300.csv"))
    ap.add_argument("--ghi", action="store_true")
    a = ap.parse_args(argv)
    khoi, dem = khoi_yaml(Path(a.csv))
    print(dem)
    if not a.ghi:
        print(khoi)
        return 0
    p = GOC / "config/default.yaml"
    y = p.read_text(encoding="utf-8")
    m = re.search(r"^  domain_categories:\n(?:^    .*\n|^\s*\n)*", y, flags=re.M)
    if not m:
        print("Không tìm thấy khối domain_categories", file=sys.stderr)
        return 1
    p.write_text(y[: m.start()] + khoi + "\n" + y[m.end():], encoding="utf-8")
    print("Đã ghi", p)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
