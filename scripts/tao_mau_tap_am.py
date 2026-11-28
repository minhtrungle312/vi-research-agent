"""Sinh khung ``cap_doc_lap`` (tập âm) để gán nhãn tay — bổ sung cho
``data/eval/cap_trung_lap_tieng_viet.json``.

Vì sao cần: bộ nhãn hiện tại chỉ có tập DƯƠNG (các cặp bài đăng lại / dịch /
dẫn lại). Không có cặp ĐỘC LẬP thật thì precision của mọi tín hiệu đo ra đều
bằng 1.0 — con số đó nói về bộ dữ liệu chứ không nói gì về detector. Chương 4
không thể báo cáo precision khi thiếu phần này.

Script KHÔNG tự gán nhãn: nó chỉ ghi khung rỗng kèm hướng dẫn, mỗi lĩnh vực
một số ô, để người gán nhãn điền. Máy không quyết được hai bài có độc lập hay
không — đó chính là phán xử cần con người.

    python scripts/tao_mau_tap_am.py            # in ra màn hình
    python scripts/tao_mau_tap_am.py --ghi      # chèn vào file nhãn

Cặp âm ĐẠT yêu cầu là cặp **khó**: cùng chủ đề, cùng thời điểm, nhưng hai toà
soạn tự thu thập (phỏng vấn riêng, số liệu tự tính, phóng viên có mặt tại chỗ).
Cặp âm VÔ DỤNG là hai bài khác chủ đề hẳn — mọi detector đều đúng trên chúng
nên chúng không phân biệt được detector tốt với detector tồi.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
DUONG_DAN_NHAN = GOC / "data/eval/cap_trung_lap_tieng_viet.json"
SO_O_MOI_LINH_VUC = 5

HUONG_DAN = (
    "Cặp bài ĐỘC LẬP thật: cùng chủ đề nhưng hai toà soạn tự thu thập "
    "(phỏng vấn riêng, số liệu tự tính, phóng viên tại chỗ). Điền doan_a/"
    "doan_b bằng đoạn văn cho thấy việc thu thập độc lập đó. Nếu hai bài "
    "cùng dẫn lại một thông cáo thì KHÔNG phải cặp âm — đó là common_source."
)


def _o_trong(stt: int, linh_vuc: str) -> dict:
    return {
        "id": f"AM{stt:02d}",
        "linh_vuc": linh_vuc,
        "chu_de": "",
        "url_a": "",
        "url_b": "",
        "doan_a": "",
        "doan_b": "",
        "ly_do_doc_lap": "",
        "confidence": "",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ghi", action="store_true", help="chèn vào file nhãn")
    parser.add_argument("--so-o", type=int, default=SO_O_MOI_LINH_VUC)
    args = parser.parse_args()

    du_lieu = json.loads(DUONG_DAN_NHAN.read_text(encoding="utf-8"))
    linh_vuc: list[str] = []
    for cum in du_lieu.get("examples", []):
        lv = cum.get("linh_vuc", "khac")
        if lv not in linh_vuc:
            linh_vuc.append(lv)

    da_co = du_lieu.get("cap_doc_lap") or []
    if da_co and args.ghi:
        print(
            f"File nhãn đã có {len(da_co)} cặp âm — script không ghi đè. "
            "Thêm ô mới bằng tay hoặc xoá phần cũ trước.",
            file=sys.stderr,
        )
        return 1

    khung = []
    stt = 1
    for lv in linh_vuc:
        for _ in range(args.so_o):
            khung.append(_o_trong(stt, lv))
            stt += 1

    if not args.ghi:
        print(json.dumps({"cap_doc_lap": khung}, ensure_ascii=False, indent=2))
        print(f"\n// {len(khung)} ô cho {len(linh_vuc)} lĩnh vực. {HUONG_DAN}")
        print("// Chạy lại với --ghi để chèn vào", DUONG_DAN_NHAN.name)
        return 0

    du_lieu["cap_doc_lap"] = khung
    du_lieu.setdefault("chu_giai", {})["cap_doc_lap"] = HUONG_DAN
    DUONG_DAN_NHAN.write_text(
        json.dumps(du_lieu, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Đã chèn {len(khung)} ô trống vào {DUONG_DAN_NHAN}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
