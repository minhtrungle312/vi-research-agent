"""Lưu lại mỗi lần chạy pipeline kèm phiên bản model — phục vụ tái lập kết
quả (mục 5.5 proposal: "Các phiên bản mô hình được cố định trong quá trình
thử nghiệm để bảo đảm khả năng so sánh và tái lập kết quả").

Đặt tách khỏi ``orchestrator.py`` có chủ đích: ``DeepResearchAgent`` giữ
thuần logic pipeline (dễ test, không side-effect ghi file); việc ghi log là
lựa chọn của nơi gọi (``cli.py`` hoặc script thực nghiệm), không phải hành vi
ngầm định của tác tử.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional
from uuid import uuid4

from ..config import AppConfig
from ..models.schemas import PipelineState


def _model_versions(config: AppConfig) -> dict[str, str]:
    return {
        "report_llm": f"{config.llm.report.provider}:{config.llm.report.model}",
        "scoring_llm": f"{config.llm.scoring.provider}:{config.llm.scoring.model}",
        # Không bước nào gọi local_reader (bóc tách dùng report_llm). Ghi tên
        # mô hình ở đây thì phụ lục tái lập sẽ liệt kê một mô hình chưa từng
        # chạy (phát hiện 19/10/2026). Ghi rõ là không dùng, giữ khoá để các
        # nơi đọc cũ không vỡ.
        "local_reader_llm": "khong_dung",
        "embedding_model": config.embedding.model,
        # Bước 3 phụ thuộc (mô hình, prompt, cách so khớp) — ghi cả ba để không
        # trộn nhầm các lần chạy khác cấu hình vào cùng một thí nghiệm.
        "extraction_llm": f"{config.llm.buoc3.provider}:{config.llm.buoc3.model}",
        "prompt_boc_tach": config.llm.buoc3.prompt_boc_tach,
        "so_khop_trich_dan": config.llm.buoc3.so_khop_trich_dan,
    }


def make_run_id() -> str:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return f"{timestamp}-{uuid4().hex[:8]}"


def save_run(
    state: PipelineState,
    config: AppConfig,
    output_dir: Path,
    *,
    run_id: str | None = None,
    events: Optional[list[dict]] = None,
) -> Path:
    """Ghi ``state`` + phiên bản model + snapshot config ra 1 file JSON.

    ``events``: các sự kiện tiến độ từng bước (API truyền vào) — giữ dòng thời
    gian của lần chạy sau khi tệp trạng thái ``runs/dang_chay/`` bị xoá, và để
    ``import_run.py`` nạp vào bảng ``step_event``.

    Trả về đường dẫn file đã ghi. Không raise nếu ``output_dir`` chưa tồn tại
    — tự tạo thư mục.
    """
    run_id = run_id or make_run_id()
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"{run_id}.json"

    payload: dict[str, Any] = {
        "run_id": run_id,
        "saved_at": datetime.now(timezone.utc).isoformat(),
        "model_versions": _model_versions(config),
        "config_snapshot": config.model_dump(mode="json"),
        "state": state.model_dump(mode="json"),
    }
    if events is not None:
        payload["events"] = events
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    return path


def load_run(path: Path) -> dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


THU_MUC_DO_DANG = "do_dang"


def save_run_do_dang(
    state: PipelineState,
    config: AppConfig,
    runs_dir: Path,
    *,
    run_id: str,
    exc: BaseException,
) -> Path:
    """Lưu phần đã làm của một lần chạy VỠ GIỮA CHỪNG vào ``runs/do_dang/``.

    Thư mục con chứ không phải ``runs/``: tệp trong ``runs/`` là dữ liệu tái
    lập thực nghiệm (``import_run.py`` và API đều quét ``runs/*.json``, không
    đệ quy), ghi state dở dang vào đó sẽ lẫn vào số liệu. Nhật ký gọi mô hình
    ``runs/<run_id>.llm.jsonl`` vẫn nằm nguyên chỗ cũ.
    """
    state.loi = f"{type(exc).__name__}: {exc}"[:2000]
    return save_run(state, config, Path(runs_dir) / THU_MUC_DO_DANG, run_id=run_id)
