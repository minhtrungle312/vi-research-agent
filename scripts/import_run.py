"""Nạp log lần chạy vào CSDL. Chạy lại bao nhiêu lần cũng ra cùng kết quả.

    python scripts/import_run.py                     # mọi tệp trong runs/
    python scripts/import_run.py runs/2026*.json     # chọn tệp
    python scripts/import_run.py --kho runs --kho-khac data/runs_cu

Tệp ``runs/<run_id>.llm.jsonl`` nếu có sẽ được nạp kèm.
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from vi_research_agent.db import (  # noqa: E402
    doc_env,
    kiem_tra_may_chu,
    make_engine,
    nap_llm_jsonl,
    nap_tep,
    session_scope,
    tao_bang,
)


def _git_commit() -> str | None:
    try:
        out = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=5,
        )
        return out.stdout.strip() or None
    except Exception:
        return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("tep", nargs="*", help="đường dẫn tệp .json")
    parser.add_argument("--kho", default=str(ROOT / "runs"))
    parser.add_argument("--env", default=str(ROOT / ".env"))
    parser.add_argument(
        "--bo-qua-canh-bao",
        action="store_true",
        help="nạp dù cấu hình máy chủ có cảnh báo mất dữ liệu",
    )
    args = parser.parse_args()

    for c in doc_env(Path(args.env)):
        print(f"CẢNH BÁO: {c}")
    paths = [Path(p) for p in args.tep] or sorted(
        p for p in Path(args.kho).glob("*.json") if not p.name.endswith(".llm.json")
    )
    if not paths:
        print("Không có tệp nào để nạp.")
        return 0

    engine = make_engine()
    info = kiem_tra_may_chu(engine)
    canh_bao = info.get("canh_bao") or []
    if canh_bao and not args.bo_qua_canh_bao:
        for c in canh_bao:
            print(f"CẢNH BÁO: {c}")
        print("Dừng lại. Sửa cấu hình máy chủ, hoặc chạy lại với --bo-qua-canh-bao.")
        return 1

    tao_bang(engine)
    commit = _git_commit()
    tong_llm = 0
    with session_scope(engine) as session:
        for path in paths:
            run_id = nap_tep(session, path, code_version=commit)
            n = nap_llm_jsonl(session, run_id, path.with_suffix(".llm.jsonl"))
            tong_llm += n
            print(f"  {path.name} → {run_id}" + (f" (+{n} lượt gọi mô hình)" if n else ""))
    print(f"Đã nạp {len(paths)} lần chạy, {tong_llm} lượt gọi mô hình.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
