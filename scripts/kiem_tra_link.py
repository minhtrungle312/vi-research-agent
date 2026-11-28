"""Kiểm tra tính sống của toàn bộ URL trong hai bộ dữ liệu thu thập tay.

Phải chạy trên MÁY CỦA BẠN (môi trường agent bị chặn allowlist, không gọi ra
được các domain báo Việt Nam). Đây là bước bắt buộc mà data/eval/
ghi_chu_phuong_phap.md yêu cầu làm trước khi dùng dữ liệu cho thực nghiệm.

    python scripts/kiem_tra_link.py

Kết quả: data/eval/link_status.csv (url, file, id, http_status, ghi_chu)

Lưu ý đọc kết quả: script dùng User-Agent mặc định của thư viện HTTP, không giả
dạng trình duyệt. Một số báo Việt Nam trả 403 cho client không phải trình duyệt.
403 vì vậy KHÔNG có nghĩa link chết — nó có nghĩa "phải mở tay để xác nhận".
Chỉ 404/410 và lỗi DNS mới là bằng chứng link không tồn tại.
"""

from __future__ import annotations

import csv
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "data" / "eval"
TIMEOUT = 20
SO_LUONG_SONG_SONG = 8


def thu_thap_url() -> list[tuple[str, str, str]]:
    """Trả về [(url, tên tệp nguồn, id cụm/câu)]."""
    ra: list[tuple[str, str, str]] = []

    cap = json.loads((EVAL / "cap_trung_lap_tieng_viet.json").read_text(encoding="utf-8"))
    for cum in cap["examples"]:
        ra.append((cum["original_url"], "cap_trung_lap", f"{cum['id']}/goc"))
        for ban in cum["duplicates"]:
            ra.append((ban["url"], "cap_trung_lap", f"{cum['id']}/{ban['relation_type']}"))

    bo = json.loads((EVAL / "bo_cau_hoi_3_linh_vuc.json").read_text(encoding="utf-8"))
    for linh_vuc in bo["linh_vuc"]:
        for cau in linh_vuc["cau_hoi"]:
            for nguon in cau["nguon"]:
                ra.append((nguon["url"], "bo_cau_hoi", cau["id"]))

    return ra


def kiem_tra_mot(muc: tuple[str, str, str]) -> dict[str, str]:
    url, tep, ma = muc
    ban_ghi = {"url": url, "file": tep, "id": ma, "http_status": "", "ghi_chu": ""}
    try:
        # HEAD trước; nhiều CMS Việt Nam không hỗ trợ HEAD nên fallback sang GET.
        resp = requests.head(url, timeout=TIMEOUT, allow_redirects=True)
        if resp.status_code in (403, 405, 501):
            resp = requests.get(url, timeout=TIMEOUT, allow_redirects=True, stream=True)
            resp.close()
        ban_ghi["http_status"] = str(resp.status_code)
        if resp.status_code == 200:
            ban_ghi["ghi_chu"] = "ok"
        elif resp.status_code in (404, 410):
            ban_ghi["ghi_chu"] = "LINK CHET - loai khoi bo du lieu"
        elif resp.status_code == 403:
            ban_ghi["ghi_chu"] = "chan client - mo tay de xac nhan"
        else:
            ban_ghi["ghi_chu"] = "can xem lai"
        if resp.url.rstrip("/") != url.rstrip("/"):
            ban_ghi["ghi_chu"] += f" | chuyen huong -> {resp.url}"
    except requests.exceptions.RequestException as exc:
        ban_ghi["http_status"] = "ERR"
        ban_ghi["ghi_chu"] = f"{type(exc).__name__}: {exc}"[:200]
    return ban_ghi


def main() -> None:
    muc_can_kiem = thu_thap_url()
    url_duy_nhat = {m[0]: m for m in muc_can_kiem}
    print(f"{len(muc_can_kiem)} mục, {len(url_duy_nhat)} URL duy nhất")

    with ThreadPoolExecutor(max_workers=SO_LUONG_SONG_SONG) as pool:
        ket_qua = list(pool.map(kiem_tra_mot, url_duy_nhat.values()))

    dich = EVAL / "link_status.csv"
    with dich.open("w", encoding="utf-8", newline="") as fh:
        ghi = csv.DictWriter(fh, fieldnames=["url", "file", "id", "http_status", "ghi_chu"])
        ghi.writeheader()
        ghi.writerows(ket_qua)

    dem: dict[str, int] = {}
    for r in ket_qua:
        dem[r["http_status"]] = dem.get(r["http_status"], 0) + 1
    print("Phân bố status:", sorted(dem.items()))
    chet = [r for r in ket_qua if r["http_status"] in ("404", "410")]
    print(f"Link chết: {len(chet)}")
    for r in chet:
        print("  ", r["id"], r["url"])
    print(f"Đã ghi {dich}")


if __name__ == "__main__":
    main()
