"""Entrypoint dòng lệnh: chạy pipeline end-to-end cho một câu hỏi nghiên cứu.

Dùng: ``python -m vi_research_agent.cli "câu hỏi nghiên cứu tiếng Việt"``
Cần biến môi trường tương ứng với provider LLM/search đã cấu hình (xem
``.env.example``).

Mỗi lần chạy được lưu vào ``runs/<run_id>.json`` (kèm phiên bản model + toàn
bộ ``PipelineState``) để phục vụ tái lập kết quả (mục 5.5 proposal) — dùng
``--no-save-run`` để tắt nếu chỉ đang thử nhanh.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Optional

from .export import to_markdown, to_metrics_csv
from .pipeline.orchestrator import DeepResearchAgent
from .llm.nhat_ky import NhatKyLLM
from .pipeline.run_logger import save_run_do_dang, make_run_id, save_run

_DEFAULT_RUNS_DIR = Path(__file__).resolve().parents[2] / "runs"


def _ghi(duong_dan: Path, noi_dung: str) -> Path:
    """Ghi UTF-8 và tự tạo thư mục cha — ``-o ket_qua/bao_cao.md`` phải chạy
    được mà không cần mkdir trước."""
    duong_dan.parent.mkdir(parents=True, exist_ok=True)
    duong_dan.write_text(noi_dung, encoding="utf-8")
    return duong_dan


def _parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="vi_research_agent.cli",
        description="Chạy tác tử nghiên cứu sâu tiếng Việt cho một câu hỏi.",
    )
    parser.add_argument("query", nargs="+", help="Câu hỏi nghiên cứu tiếng Việt")
    parser.add_argument(
        "--no-save-run",
        action="store_true",
        help="Không lưu log kết quả chạy vào runs/ (mặc định có lưu).",
    )
    parser.add_argument(
        "--runs-dir",
        default=str(_DEFAULT_RUNS_DIR),
        help="Thư mục lưu log kết quả chạy (mặc định: agent/runs/).",
    )
    parser.add_argument(
        "-o",
        "--xuat",
        metavar="TỆP",
        help=(
            "Ghi báo cáo Markdown ra tệp (ví dụ: bao_cao.md). Kèm theo sẽ ghi "
            "bảng chỉ số EEC/IR ra <TỆP>.chi_so.csv."
        ),
    )
    parser.add_argument(
        "--xuat-json",
        metavar="TỆP",
        help="Ghi BilingualReport dạng JSON ra tệp thay vì in ra stdout.",
    )
    return parser.parse_args(argv)


def _ensure_utf8_stdio() -> None:
    """Console mặc định trên Windows (cp1252/cp850) không encode được tiếng
    Việt có dấu — không ép UTF-8 thì ``print()`` sẽ crash với
    ``UnicodeEncodeError`` ngay khi in ra dấu tiếng Việt đầu tiên (đã tái hiện
    được lỗi này khi chạy trên PowerShell/cmd mặc định)."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(encoding="utf-8", errors="replace")


def main(argv: Optional[list[str]] = None) -> int:
    _ensure_utf8_stdio()
    args = _parse_args(argv if argv is not None else sys.argv[1:])
    query = " ".join(args.query)

    # run_id cấp TRƯỚC khi chạy: nhật ký gọi mô hình ghi theo dòng trong lúc
    # chạy nên phải biết tên tệp từ đầu; cùng run_id được dùng lại khi lưu log
    # để hai tệp khớp nhau.
    run_id = make_run_id()
    agent = DeepResearchAgent()
    # Agent giả lập trong test không có phương thức này.
    if not args.no_save_run and hasattr(agent, "bat_nhat_ky_llm"):
        agent.bat_nhat_ky_llm(NhatKyLLM.cho_run(Path(args.runs_dir), run_id), run_id)
    try:
        state = agent.run(query)
    except Exception as exc:
        # Lưu phần đã trả tiền trước khi để lỗi nổi lên: lần chạy 17/10/2026
        # vỡ ở bước 6 và mất trắng 30 lượt đọc nguồn.
        dang_chay = getattr(agent, "trang_thai_dang_chay", None)
        if not args.no_save_run and dang_chay is not None:
            p = save_run_do_dang(
                dang_chay, agent.config, Path(args.runs_dir), run_id=run_id, exc=exc
            )
            print(f"\n(Lần chạy vỡ — đã lưu phần đã làm: {p})", file=sys.stderr)
        raise

    assert state.report is not None
    print("=" * 80)
    print("TÓM TẮT (VI):", state.report.summary_vi)
    print("-" * 80)
    print("SUMMARY (EN):", state.report.summary_en)
    print("=" * 80)
    for statement in state.report.statements:
        print(f"- {statement.text_vi}")
        print(f"  {statement.text_en}")
        for url in statement.source_urls:
            print(f"  nguồn: {url}")
        print()

    # Đọc chỉ số từ báo cáo, không từ ``state.metrics``: phần export cũng đọc
    # ``report.evidence_metrics``, nên để hai nguồn thì màn hình và tệp báo cáo
    # có thể nói khác nhau mà không ai thấy. ``state.metrics`` vẫn giữ nguyên
    # cho log tái lập.
    print("Chỉ số EEC/IR theo từng nhận định:")
    for m in state.report.evidence_metrics:
        print(
            f"  claim={m.claim_id} n={m.raw_source_count} "
            f"EEC={m.effective_evidence_count:.2f} IR={m.independence_ratio:.2f}"
        )

    bao_cao_json = json.dumps(
        state.report.model_dump(mode="json"), ensure_ascii=False, indent=2
    )
    if args.xuat_json:
        duong_dan = _ghi(Path(args.xuat_json), bao_cao_json)
        print(f"\n(Đã ghi JSON báo cáo: {duong_dan})")
    elif not args.xuat:
        # Giữ hành vi cũ khi không chỉ định tệp nào: JSON ra stdout, để các
        # lệnh đang pipe kết quả sang chỗ khác không bị hỏng.
        print(bao_cao_json)

    if args.xuat:
        md_path = _ghi(
            Path(args.xuat),
            to_markdown(
                state.report,
                state.sources,
                agent.config.report,
                state.evidence,
                state.dependency_edges,
                state.source_profiles,
                state.plan,
            ),
        )
        csv_path = _ghi(
            Path(args.xuat).with_suffix(Path(args.xuat).suffix + ".chi_so.csv"),
            to_metrics_csv(state.report),
        )
        print(f"\n(Đã ghi báo cáo Markdown: {md_path})")
        print(f"(Đã ghi bảng chỉ số: {csv_path})")

    if not args.no_save_run:
        run_path = save_run(state, agent.config, Path(args.runs_dir), run_id=run_id)
        print(f"\n(Đã lưu log lần chạy: {run_path})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
