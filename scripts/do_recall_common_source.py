"""Đo recall của tín hiệu ``common_source`` trên 9 cạnh có nhãn.

    python scripts/do_recall_common_source.py            # cần toan_van/ đã tải
    python scripts/do_recall_common_source.py --phu-dau-hieu

Chế độ mặc định là phép đo thật, cần ``data/eval/toan_van/`` (chạy
``scripts/tai_toan_van.py`` trước). Chế độ ``--phu-dau-hieu`` chạy được không
cần mạng nhưng KHÔNG cho ra recall — xem docstring
``vi_research_agent/evaluation/recall_common_source.py``.

Kết quả ghi ra ``data/eval/recall_common_source.md``.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from vi_research_agent.config import load_config  # noqa: E402
from vi_research_agent.evaluation import recall_common_source as rcs  # noqa: E402

EVAL = ROOT / "data" / "eval"


def _o(gia_tri: str) -> str:
    """Khoá ``cq:`` chứa ký tự ``|`` (cơ quan|ngày) nên phải escape, không thì vỡ bảng."""
    return gia_tri.replace("|", r"\|")


def _bang(dong: list[list[str]], dau: list[str]) -> str:
    ra = ["| " + " | ".join(dau) + " |", "| " + " | ".join("---" for _ in dau) + " |"]
    ra += ["| " + " | ".join(_o(o) for o in hang) + " |" for hang in dong]
    return "\n".join(ra)


def main() -> None:
    dt = argparse.ArgumentParser(description=__doc__)
    dt.add_argument(
        "--phu-dau-hieu",
        action="store_true",
        help="chỉ đo độ phủ loại dấu hiệu từ ghi chú (không cần toàn văn, KHÔNG phải recall)",
    )
    doi_so = dt.parse_args()

    du_lieu = json.loads((EVAL / "cap_trung_lap_tieng_viet.json").read_text(encoding="utf-8"))
    cau_hinh = load_config(ROOT / "config" / "default.yaml").evidence_merging

    phan: list[str] = ["# Độ nhạy của tín hiệu `common_source`", ""]

    if doi_so.phu_dau_hieu:
        bc = rcs.do_phu_dau_hieu(du_lieu["examples"])
        co = sum(1 for c in bc.canh if c.co_khoa)
        print(f"Phủ loại dấu hiệu: {co}/{len(bc.canh)} = {bc.ty_le_phu:.1%} (KHÔNG phải recall)")
        phan += [
            "## Độ phủ loại dấu hiệu (một phía, từ ghi chú người gán nhãn)",
            "",
            "**Đây KHÔNG phải recall.** Chỉ trả lời: lược đồ khoá có phủ được các",
            "loại dấu hiệu người gán nhãn thực sự gặp hay không.",
            "",
            f"Có khoá: **{co}/{len(bc.canh)}** ({bc.ty_le_phu:.1%}). "
            f"Phân bố loại khoá: {dict(bc.phan_bo_loai_khoa())}",
            "",
            _bang(
                [
                    [c.cum, c.domain, "có" if c.co_khoa else "không",
                     "/".join(c.loai_khoa) or "-", ", ".join(c.khoa) or "-"]
                    for c in bc.canh
                ],
                ["cụm", "domain", "có khoá", "loại", "khoá"],
            ),
        ]
    else:
        toan_van = rcs.nap_toan_van(EVAL / "toan_van")
        if not toan_van:
            print(
                "Chưa có toàn văn trong data/eval/toan_van/.\n"
                "Chạy: python scripts/tai_toan_van.py\n"
                "Hoặc chạy nhanh phép đo phủ dấu hiệu: --phu-dau-hieu",
                file=sys.stderr,
            )
            raise SystemExit(2)

        bc = rcs.do_recall(
            du_lieu["examples"],
            toan_van=toan_van,
            weight=cau_hinh.common_source_weight,
            context_window=cau_hinh.common_source_context_window,
        )
        do_duoc = bc.canh_do_duoc
        recall_txt = f"{bc.recall:.1%}" if bc.recall is not None else "không đo được"
        print(
            f"Toàn văn: {len(toan_van)} bài | cạnh đo được {len(do_duoc)}/{len(bc.canh)} "
            f"| recall = {recall_txt}"
        )
        phan += [
            "## Recall trên toàn văn",
            "",
            f"- Toàn văn đã tải: **{len(toan_van)}** bài",
            f"- Cạnh có nhãn đo được: **{len(do_duoc)}/{len(bc.canh)}** "
            f"(còn lại thiếu toàn văn, không tính vào recall)",
            f"- Recall: **{recall_txt}** ({bc.so_bat_duoc}/{len(do_duoc)})",
            f"- Phân bố loại khoá bắt được: {dict(bc.phan_bo_loai_khoa())}",
            "",
            _bang(
                [
                    [
                        c.cum,
                        c.domain,
                        "thiếu toàn văn" if c.thieu_van_ban else ("bắt" if c.bat_duoc else "TRƯỢT"),
                        "/".join(c.loai_khoa) or "-",
                        ", ".join(c.khoa_khop) or "-",
                        c.confidence,
                    ]
                    for c in bc.canh
                ],
                ["cụm", "domain", "kết quả", "loại khoá", "khoá khớp", "confidence"],
            ),
            "",
            "## Cặp nghi ngờ (detector nối, nhãn ghi loại khác)",
            "",
            "Không phải dương tính giả: hai bài đăng lại nhau đương nhiên cùng nguồn",
            "gốc. Cần phán xử tay để biết là trùng tín hiệu hay sai.",
            "",
            (
                _bang(
                    [[a, b[:60], c[:60], n] for a, b, c, n in bc.cap_nghi_ngo],
                    ["cụm", "url a", "url b", "nhãn thật"],
                )
                if bc.cap_nghi_ngo
                else "_Không có._"
            ),
        ]
        if bc.url_thieu_van_ban:
            phan += ["", "## URL còn thiếu toàn văn", ""]
            phan += [f"- {u}" for u in sorted(set(bc.url_thieu_van_ban))]

    dich = EVAL / "recall_common_source.md"
    dich.write_text("\n".join(phan) + "\n", encoding="utf-8")
    print(f"Đã ghi {dich}")


if __name__ == "__main__":
    main()
