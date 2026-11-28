"""Đo precision/recall của sáu tín hiệu phụ thuộc trên bộ nhãn thủ công.

    python scripts/do_tin_hieu.py                       # chỉ tín hiệu văn bản
    python scripts/do_tin_hieu.py --toan-van data/eval/toan_van
    python scripts/do_tin_hieu.py --embedding           # nạp BGE-M3 (cần mạng lần đầu)

Không truyền ``--embedding`` thì hai tín hiệu dựa trên độ tương đồng được
báo "chưa đo được" chứ không bị tính thành 0 — xem docstring của
``evaluation/do_tin_hieu.py`` để biết vì sao phân biệt này quan trọng.

Precision chỉ có số khi bộ nhãn đã có tập âm (``cap_doc_lap``); chạy
``scripts/tao_mau_tap_am.py`` để sinh khung điền.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

from vi_research_agent.config import AppConfig  # noqa: E402
from vi_research_agent.evaluation.do_tin_hieu import (  # noqa: E402
    bang_ket_qua,
    do_tin_hieu,
    nap_cap_co_nhan,
)

MAC_DINH_NHAN = GOC / "data/eval/cap_trung_lap_tieng_viet.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nhan", type=Path, default=MAC_DINH_NHAN)
    parser.add_argument("--toan-van", type=Path, default=None)
    parser.add_argument(
        "--embedding",
        action="store_true",
        help="nạp mô hình nhúng để đo hai tín hiệu tương đồng",
    )
    args = parser.parse_args()

    cap, thieu = nap_cap_co_nhan(args.nhan, args.toan_van)
    if not cap:
        print(
            "Không có cặp nào đo được. Cần một trong hai:\n"
            "  - tải toàn văn: python scripts/tai_toan_van.py, rồi --toan-van\n"
            "  - hoặc điền trường doan_dau_hieu / doan_dau_hieu_goc trong bộ nhãn",
            file=sys.stderr,
        )
        return 2

    ma_hoa = None
    if args.embedding:
        from vi_research_agent.preprocessing.embeddings import (  # noqa: E402
            EmbeddingModel,
        )

        model = EmbeddingModel(AppConfig().embedding.model)
        ma_hoa = lambda text: list(model.encode([text])[0])  # noqa: E731

    bao_cao = do_tin_hieu(
        cap,
        config=AppConfig().evidence_merging,
        ma_hoa=ma_hoa,
        bo_qua_thieu_van_ban=thieu,
    )
    print(f"{bao_cao.so_cap_duong} cặp dương · {bao_cao.so_cap_am} cặp âm\n")
    for dong in bang_ket_qua(bao_cao):
        print(dong)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
