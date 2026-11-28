"""Chấm nhãn người cho bất đồng (docs/HUONG_DAN_GAN_NHAN_BAT_DONG.md).

    python scripts/cham_nhan_bat_dong.py                # κ giữa 2 người + chấm theo người 1
    python scripts/cham_nhan_bat_dong.py --nhan-chot    # chấm theo nhãn đã thống nhất (ghi_chu_1 = nhãn chốt nếu có)

Định nghĩa:
* Báo cáo IN một cặp là "đúng" khi người gán ``mau_thuan`` hoặc ``cap_nhat``
  (cả hai đều là thông tin người đọc cần thấy); in đúng MỤC khi nhãn người
  trùng mục hệ thống (mau_thuan ↔ "không thống nhất", cap_nhat ↔ "đã thay đổi").
* Bỏ sót: cặp hệ thống LOẠI mà người gán ``mau_thuan``/``cap_nhat``. Chỉ đo
  được trong các cặp đã qua phân xử — mâu thuẫn chưa từng được chọn làm ứng
  viên không nằm trong phiếu (giới hạn của phép đo).
"""
from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
NHAN = {"mau_thuan", "cap_nhat", "khac_pham_vi", "chi_tiet", "khong_ro"}
CO_ICH = {"mau_thuan", "cap_nhat"}


def _doc(p: Path) -> list[dict]:
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        sys.path.insert(0, str(GOC / "src"))
        from vi_research_agent.danh_gia.doc_phieu import doc_trang

        return doc_trang(p, "Bat_dong")
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return None if pe == 1 else (po - pe) / (1 - pe)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    # Mặc định từ 15/11/2026: nhãn MÙ của hai người + nhãn chốt sau thống nhất
    # (data/nhan/bat_dong_phat_lai50_nhan_mu.csv, dựng từ nhan_chot.json).
    # Lượt gán đầu có cột gợi ý mô hình nên nhãn trùng gợi ý 98,6% — KHÔNG dùng để
    # chấm; vẫn đọc được bằng --phieu data/nhan/gan_nhan_phat_lai50.xlsx.
    # Phiếu cũ ghi50: --phieu data/nhan/bat_dong_ghi50_phieu.csv --khoa data/nhan/bat_dong_ghi50_khoa.csv
    ap.add_argument("--phieu", default=str(GOC / "data/nhan/bat_dong_phat_lai50_nhan_mu.csv"))
    ap.add_argument("--khoa", default=str(GOC / "data/nhan/bat_dong_phat_lai50_khoa.csv"))
    ap.add_argument("--nhan-chot", action="store_true")
    a = ap.parse_args(argv)
    phieu = {r["ma"]: r for r in _doc(Path(a.phieu))}
    khoa = {r["ma"]: r for r in _doc(Path(a.khoa))}

    def chuan(x: str) -> str:
        x = (x or "").strip().lower()
        return x if x in NHAN else ""

    hai = [(chuan(r["nhan_nguoi_1"]), chuan(r["nhan_nguoi_2"])) for r in phieu.values()]
    du = [(x, y) for x, y in hai if x and y]
    print(f"Đã gán: người 1 {sum(1 for x, _ in hai if x)}/{len(hai)}, người 2 {sum(1 for _, y in hai if y)}/{len(hai)}")
    if du:
        k5 = kappa([x for x, _ in du], [y for _, y in du])
        k2 = kappa([str(x in CO_ICH) for x, _ in du], [str(y in CO_ICH) for _, y in du])
        print(f"κ (5 nhãn) = {k5:.3f} · κ (có ích / không) = {k2:.3f} · trên {len(du)} cặp cả hai cùng gán")

    goi = [(chuan(r["nhan_nguoi_2"]), chuan(r.get("goi_y_nhan", ""))) for r in phieu.values()]
    goi = [(x, y) for x, y in goi if x and y]
    if goi:
        print(f"κ người 2 với gợi ý mô hình (5 nhãn) = {kappa([x for x, _ in goi], [y for _, y in goi]):.3f} "
              f"· trên {len(goi)} cặp (người 1 có thể đã xem gợi ý nên không so)")

    def nhan_cuoi(r: dict) -> str:
        if a.nhan_chot:
            return chuan(r.get("nhan_chot", "")) or chuan(r.get("ghi_chu_1", "")) or chuan(r["nhan_nguoi_1"])
        return chuan(r["nhan_nguoi_1"])

    nhom: dict[str, Counter] = {}
    for ma, r in phieu.items():
        n = nhan_cuoi(r)
        if not n:
            continue
        k = khoa[ma]
        muc = "loai" if k["_he_thong"] == "loai" else ("cap_nhat" if k["_loai"] == "cap_nhat" else "mau_thuan")
        nhom.setdefault(muc, Counter())[n] += 1
    for muc, ten in (("mau_thuan", 'Mục "không thống nhất"'), ("cap_nhat", 'Mục "đã thay đổi"'), ("loai", "Bị loại")):
        c = nhom.get(muc, Counter())
        tong = sum(c.values())
        if not tong:
            continue
        co_ich = sum(c[x] for x in CO_ICH)
        dong = f"{ten}: {tong} cặp · {dict(c)}"
        if muc == "loai":
            dong += f" · BỎ SÓT (người gán mâu thuẫn/cập nhật) = {co_ich}/{tong}"
        else:
            dong += f" · precision (có ích) = {co_ich / tong:.1%} · đúng mục = {c[muc] / tong:.1%}"
        print(dong)
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    raise SystemExit(main())
