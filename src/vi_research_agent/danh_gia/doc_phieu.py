"""Đọc phiếu gán nhãn Excel (data/nhan/gan_nhan_phat_lai50.xlsx, 13/11/2026).

Tiêu đề cột trong tệp là tiếng Việt cho người gán; hàm này đổi về tên trường
mà các script chấm dùng (nhan, nhan_2, nhan_nguoi_1…). Thêm cột "NHÃN CHỐT"
(sau khi hai người thống nhất) thì nó được đọc thành ``nhan_chot``.
"""
from __future__ import annotations

from pathlib import Path

DOI_TEN = {
    "cap_id": "cap_id", "mã": "ma", "stt": "stt", "tập (dev/test)": "tap", "câu hỏi": "cau_hoi_id",
    "nhãn người 1 (d0–d4)": "nhan_nguoi_1", "nhãn người 2 (d0–d4)": "nhan_nguoi_2",
    "nhãn người 1": "nhan_nguoi_1", "nhãn người 2": "nhan_nguoi_2",
    "bên mới hơn (người 1)": "ben_moi_hon_1", "bên mới hơn (người 2)": "ben_moi_hon_2",
    "ghi chú người 1": "ghi_chu_1", "ghi chú người 2": "ghi_chu_2",
    "ưu tiên người 2 (x)": "uu_tien_nguoi_2",
    "gợi ý nhãn": "goi_y_nhan", "gợi ý bên mới hơn": "goi_y_ben_moi_hon", "độ chắc gợi ý": "goi_y_chac",
    "nhãn chốt": "nhan_chot", "nhãn chốt (sau thảo luận)": "nhan_chot", "nhan_chot": "nhan_chot",
}


def doc_trang(path: Path, trang: str) -> list[dict]:
    from openpyxl import load_workbook

    wb = load_workbook(Path(path), read_only=True, data_only=True)
    if trang not in wb.sheetnames:
        raise ValueError(f"{path}: không có trang {trang!r} (có: {wb.sheetnames})")
    hang = wb[trang].iter_rows(values_only=True)
    tieu_de = [str(x or "").strip() for x in next(hang)]
    ten = [DOI_TEN.get(t.lower(), t) for t in tieu_de]
    ra = []
    for r in hang:
        if r is None or all(v in (None, "") for v in r):
            continue
        ra.append({k: ("" if v is None else str(v).strip()) for k, v in zip(ten, r)})
    wb.close()
    return ra
