"""Chạy thí nghiệm cắt bỏ (ablation) sáu tín hiệu phụ thuộc trên các lần
chạy đã lưu trong ``runs/`` — proposal mục 5.4.

    python scripts/chay_ablation.py                      # mọi file trong runs/
    python scripts/chay_ablation.py runs/2026....json    # một lần chạy
    python scripts/chay_ablation.py --csv bang_4_2.csv

KHÔNG gọi LLM, KHÔNG ra mạng, KHÔNG cần API key: script chỉ dựng lại đồ thị
phụ thuộc từ bằng chứng đã lưu, nên chạy lại bao nhiêu lần cũng được.

Điều kiện: phải có ít nhất một lần chạy thật trong ``runs/``. Bằng chứng
trong log phải còn trường ``embedding``; nếu lần chạy được lưu mà không có
embedding thì hai tín hiệu dựa trên độ tương đồng sẽ không sinh cạnh nào và
script cảnh báo thay vì âm thầm báo số 0.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(GOC / "src"))

from vi_research_agent.config import AppConfig, EvidenceMergingConfig  # noqa: E402
from vi_research_agent.evaluation.ablation import (  # noqa: E402
    bang_csv,
    cap_chong_lan,
    chay_ablation,
    nhom_theo_claim,
)
from vi_research_agent.models.schemas import ExtractedEvidence, Source  # noqa: E402
from vi_research_agent.pipeline.run_logger import load_run  # noqa: E402


def _doc_cac_lan_chay(duong_dan: list[Path]) -> tuple[list, list, EvidenceMergingConfig]:
    evidence: list[ExtractedEvidence] = []
    sources: list[Source] = []
    config: EvidenceMergingConfig | None = None

    for p in duong_dan:
        payload = load_run(p)
        state = payload["state"]
        evidence += [ExtractedEvidence.model_validate(e) for e in state["evidence"]]
        sources += [Source.model_validate(s) for s in state["sources"]]
        if config is None:
            snapshot = payload.get("config_snapshot") or {}
            if "evidence_merging" in snapshot:
                config = EvidenceMergingConfig.model_validate(
                    snapshot["evidence_merging"]
                )
    return evidence, sources, config or AppConfig().evidence_merging


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "runs",
        nargs="*",
        type=Path,
        help="file log lần chạy; mặc định là mọi *.json trong runs/",
    )
    parser.add_argument("--csv", type=Path, help="ghi bảng kết quả ra file CSV")
    parser.add_argument(
        "--chong-lan",
        action="store_true",
        help="in thêm ma trận chồng lấn giữa các cặp tín hiệu",
    )
    args = parser.parse_args()

    duong_dan = args.runs or sorted((GOC / "runs").glob("*.json"))
    if not duong_dan:
        print(
            "Không có lần chạy nào trong runs/. Ablation cần bằng chứng thật:\n"
            "  python -m vi_research_agent.cli \"<câu hỏi>\"\n"
            "rồi chạy lại script này.",
            file=sys.stderr,
        )
        return 2

    evidence, sources, config = _doc_cac_lan_chay(list(duong_dan))
    if not evidence:
        print("Các lần chạy không có bằng chứng nào.", file=sys.stderr)
        return 2

    thieu_embedding = sum(1 for e in evidence if e.embedding is None)
    if thieu_embedding:
        print(
            f"CẢNH BÁO: {thieu_embedding}/{len(evidence)} bằng chứng không có "
            "embedding trong log — hai tín hiệu dựa trên độ tương đồng sẽ cho "
            "số cạnh thấp hơn thực tế.",
            file=sys.stderr,
        )

    nhom = nhom_theo_claim(evidence)
    ket_qua = chay_ablation(nhom, sources, config)

    print(f"{len(duong_dan)} lần chạy · {len(nhom)} claim · {len(evidence)} bằng chứng\n")
    tieu_de = f"{'cấu hình':<34}{'ΣEEC':>9}{'IR':>8}{'cạnh':>7}{'cặp':>6}{'riêng':>7}{'ΔEEC':>9}"
    print(tieu_de)
    print("-" * len(tieu_de))
    for d in ket_qua:
        rieng = str(d.so_cap_doc_quyen) if d.ten_cau_hinh.startswith(("bo:", "chi:")) else ""
        print(
            f"{d.ten_cau_hinh:<34}{d.tong_eec:>9.3f}{d.ir_tong_hop:>8.3f}"
            f"{d.so_canh:>7}{d.so_cap_phu_thuoc:>6}{rieng:>7}{d.delta_eec:>+9.3f}"
        )

    if args.chong_lan:
        print("\nChồng lấn (số cặp bằng chứng mà cả hai tín hiệu cùng bắt):")
        for (a, b), n in sorted(
            cap_chong_lan(nhom, sources, config).items(), key=lambda kv: -kv[1]
        ):
            if n:
                print(f"  {a} ∩ {b}: {n}")

    if args.csv:
        args.csv.write_text(bang_csv(ket_qua), encoding="utf-8")
        print(f"\nĐã ghi {args.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
