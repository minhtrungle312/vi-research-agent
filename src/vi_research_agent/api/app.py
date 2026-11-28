"""HTTP API cho giao diện web — bốn nhóm endpoint, không hơn.

Nguyên tắc: **API là lớp ĐỌC trên ``runs/``, không phải một model dữ liệu thứ
hai.** ``pipeline/run_logger.py`` đã ghi mỗi lần chạy thành một file JSON chứa
đủ ``plan / sources / claims / evidence / dependency_edges / metrics / report``
kèm ``model_versions`` và ``config_snapshot``. Tab lịch sử, khung chat và panel
chi tiết đều là ba cách trình bày cùng một file đó. Thêm một cơ sở dữ liệu ở
giữa sẽ tạo ra chỗ cho hai nguồn dữ liệu phân kỳ — đúng loại lỗi vừa phải gộp
lại ở ``cli.py`` (chỉ số in ra màn hình từng đọc ``state.metrics`` còn phần
export đọc ``report.evidence_metrics``).

Endpoint:

* ``POST /api/runs`` → ``202 {run_id}``, chạy nền.
* ``GET  /api/runs`` → danh sách cho tab lịch sử (đã xong + đang chạy).
* ``GET  /api/runs/{run_id}`` → toàn bộ payload cho panel chi tiết.
* ``GET  /api/runs/{run_id}/events`` → SSE tiến độ (có phát lại).
* ``GET  /api/runs/{run_id}/export.md`` → Markdown, dùng lại ``export.to_markdown``.

``agent_factory`` mặc định dựng ``DeepResearchAgent`` thật (cần API key), test
truyền factory giả lập vào — cùng quy ước tiêm phụ thuộc với phần còn lại repo.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse, StreamingResponse
from pydantic import BaseModel, Field

from ..config import AppConfig, load_config
from ..evidence.source_trust import lap_ho_so_nguon
from ..export import to_markdown
from ..models.schemas import PipelineState
from .jobs import Job, JobRegistry
from .trang_thai import DongBoDB, SoTrangThai

_DEFAULT_RUNS_DIR = Path(__file__).resolve().parents[3] / "runs"


class YeuCauChay(BaseModel):
    query: str = Field(min_length=1)


def _agent_factory_that(config: AppConfig) -> Callable[..., Any]:
    def _tao(*, on_step=None):
        # Import muộn: ``DeepResearchAgent()`` không tham số sẽ đi tạo LLM
        # client và tải BGE-M3. Để ở mức module thì chỉ cần import app là đã
        # đòi API key, làm test và ``--help`` cũng vỡ.
        from ..pipeline.orchestrator import DeepResearchAgent

        return DeepResearchAgent(config=config, on_step=on_step)

    return _tao


def _doc_run(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _tom_tat_run(payload: dict) -> dict:
    """Rút gọn một run thành một dòng cho tab lịch sử.

    Chỉ đọc những trường cần cho danh sách: file run đầy đủ có thể tới vài MB
    (toàn văn nguồn + vector nhúng), nạp hết chỉ để hiện tiêu đề là vô ích.
    """
    state = payload.get("state") or {}
    metrics = state.get("metrics") or []
    eec = [m.get("effective_evidence_count") for m in metrics if m.get("effective_evidence_count") is not None]
    plan = state.get("plan") or {}
    report = state.get("report") or {}
    return {
        "run_id": payload.get("run_id"),
        "query": plan.get("original_query") or report.get("query") or "",
        "saved_at": payload.get("saved_at"),
        "status": "done",
        "so_nguon": len(state.get("sources") or []),
        "so_nhan_dinh": len(metrics),
        "so_canh_phu_thuoc": len(state.get("dependency_edges") or []),
        "eec_trung_binh": round(sum(eec) / len(eec), 3) if eec else None,
    }


def _tom_tat_trang_thai(tt: dict) -> dict:
    """Dòng lịch sử cho lần chạy chỉ còn trong ``runs/dang_chay/``."""
    ev = tt.get("events") or []
    return {
        "run_id": tt.get("run_id"),
        "query": tt.get("query", ""),
        "saved_at": tt.get("created_at"),
        "status": tt.get("status"),
        "error": tt.get("error"),
        "gian_doan": tt.get("gian_doan", False),
        "buoc_da_xong": sum(1 for e in ev if e.get("state") == "done"),
        "buoc_hien_tai": ev[-1].get("label") if ev else None,
    }


def _tom_tat_job(job: Job) -> dict:
    """Job đang chạy/đã vỡ chưa có file trong ``runs/`` nên phải mô tả riêng."""
    xong = [e for e in job.events if e.get("state") == "done"]
    return {
        "run_id": job.run_id,
        "query": job.query,
        "saved_at": job.created_at,
        "status": job.status,
        "error": job.error,
        "buoc_da_xong": len(xong),
        "buoc_hien_tai": job.events[-1].get("label") if job.events else None,
    }


def create_app(
    *,
    agent_factory: Optional[Callable[..., Any]] = None,
    config: Optional[AppConfig] = None,
    runs_dir: Optional[Path] = None,
    cors_origins: Optional[list[str]] = None,
    dong_bo_db: Optional[DongBoDB] = None,
) -> FastAPI:
    """``dong_bo_db``: sao trạng thái từng lần chạy sang CSDL. Mặc định TẮT —
    chỉ ``server.app_factory`` bật theo ``VRA_DATABASE_URL``, để chạy test trên
    máy có ``.env`` không ghi hàng giả vào CSDL thật."""
    cfg = config or load_config()
    runs_path = Path(runs_dir) if runs_dir else _DEFAULT_RUNS_DIR
    registry = JobRegistry(
        agent_factory=agent_factory or _agent_factory_that(cfg),
        config=cfg,
        runs_dir=runs_path,
        so_trang_thai=SoTrangThai(runs_path, dong_bo_db=dong_bo_db),
    )

    app = FastAPI(title="Vietnamese Deep Research Agent", version="0.1.0")
    # Dev: Vite chạy ở cổng khác nên trình duyệt coi là cross-origin. Mặc định
    # chỉ mở cho localhost — không dùng "*" để khỏi thành thói quen mang lên
    # môi trường khác.
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins or ["http://localhost:5173", "http://127.0.0.1:5173"],
        allow_methods=["GET", "POST"],
        allow_headers=["*"],
    )
    app.state.registry = registry
    app.state.runs_dir = runs_path

    def _tim_file_run(run_id: str) -> Path:
        # Chặn path traversal: run_id đi thẳng vào tên file. `make_run_id()`
        # chỉ sinh [0-9A-Za-z-] nhưng giá trị này đến từ URL nên không tin được.
        if not run_id.replace("-", "").isalnum():
            raise HTTPException(status_code=400, detail="run_id không hợp lệ")
        path = runs_path / f"{run_id}.json"
        if not path.is_file():
            raise HTTPException(status_code=404, detail=f"Không có run {run_id}")
        return path

    @app.post("/api/runs", status_code=202)
    def tao_run(yeu_cau: YeuCauChay) -> dict:
        job = registry.submit(yeu_cau.query.strip())
        return {"run_id": job.run_id, "status": job.status}

    @app.get("/api/runs")
    def liet_ke_runs() -> dict:
        dong = [_tom_tat_job(j) for j in registry.tat_ca() if j.status != "done"]
        da_liet_ke = {d["run_id"] for d in dong}
        # Lần chạy không còn trong RAM (server đã khởi động lại) nhưng còn tệp
        # trạng thái: đã vỡ hoặc bị gián đoạn — vẫn phải hiện trong lịch sử.
        for tt in registry.trang_thai.tat_ca():
            if tt.get("run_id") not in da_liet_ke and tt.get("status") != "done":
                dong.append(_tom_tat_trang_thai(tt))
                da_liet_ke.add(tt["run_id"])
        if runs_path.is_dir():
            for path in sorted(runs_path.glob("*.json"), reverse=True):
                try:
                    payload = _doc_run(path)
                except (json.JSONDecodeError, OSError):
                    # File dở dang hoặc bị sửa tay: bỏ qua một dòng lịch sử còn
                    # hơn để cả tab lịch sử trả 500.
                    continue
                if payload.get("run_id") in da_liet_ke:
                    continue
                dong.append(_tom_tat_run(payload))
        dong.sort(key=lambda d: d.get("saved_at") or "", reverse=True)
        return {"runs": dong}

    @app.get("/api/runs/{run_id}")
    def chi_tiet_run(run_id: str) -> dict:
        job = registry.get(run_id)
        if job is not None and job.status != "done":
            return {
                "run_id": run_id,
                "status": job.status,
                "query": job.query,
                "error": job.error,
                "events": job.events,
                "state": None,
            }
        tt = _trang_thai_luu(run_id)
        if tt is not None:
            return {
                "run_id": run_id,
                "status": tt.get("status"),
                "query": tt.get("query"),
                "error": tt.get("error"),
                "gian_doan": tt.get("gian_doan", False),
                "events": tt.get("events") or [],
                "state": None,
            }
        payload = _doc_run(_tim_file_run(run_id))
        payload["status"] = "done"
        payload.setdefault("events", [])
        return payload

    def _trang_thai_luu(run_id: str) -> Optional[dict]:
        if not run_id.replace("-", "").isalnum():
            raise HTTPException(status_code=400, detail="run_id không hợp lệ")
        if (runs_path / f"{run_id}.json").is_file():
            return None  # đã xong: tệp kết quả là nguồn sự thật
        tt = registry.trang_thai.doc(run_id)
        return tt if tt and tt.get("status") != "done" else None

    @app.get("/api/runs/{run_id}/events")
    def su_kien_run(run_id: str) -> StreamingResponse:
        job = registry.get(run_id)
        if job is None:
            # Không còn trong RAM (server đã khởi động lại). Còn tệp trạng thái
            # (đã vỡ/bị gián đoạn) thì phát lại các bước đã chạy rồi kết thúc;
            # còn tệp kết quả thì chỉ cần báo "không phải đang chạy".
            tt = _trang_thai_luu(run_id)
            if tt is None:
                _tim_file_run(run_id)

            def _xong():
                for e in (tt or {}).get("events") or []:
                    yield _dong_sse(e)
                yield _dong_sse(
                    {
                        "type": "end",
                        "status": (tt or {}).get("status", "done"),
                        "error": (tt or {}).get("error"),
                        "run_id": run_id,
                    }
                )

            return StreamingResponse(_xong(), media_type="text/event-stream")

        def _stream():
            for payload in registry.theo_doi(job):
                # None = nhịp heartbeat: dòng chú thích SSE, EventSource bỏ qua
                # (không gọi onmessage) nhưng kết nối không còn im lặng.
                yield ": ping\n\n" if payload is None else _dong_sse(payload)

        return StreamingResponse(
            _stream(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    @app.get("/api/runs/{run_id}/export.md", response_class=PlainTextResponse)
    def xuat_markdown(run_id: str) -> str:
        payload = _doc_run(_tim_file_run(run_id))
        state = PipelineState.model_validate(payload["state"])
        if state.report is None:
            raise HTTPException(status_code=409, detail="Run này chưa có báo cáo")
        return to_markdown(
            state.report,
            state.sources,
            cfg.report,
            state.evidence,
            state.dependency_edges,
            _ho_so_nguon(state, cfg),
            state.plan,
        )

    return app


def _ho_so_nguon(state: PipelineState, cfg: AppConfig) -> list:
    """Hồ sơ tin cậy của run, tính bù cho các run cũ.

    Run chạy sau thay đổi này đã có sẵn ``state.source_profiles``. Log cũ
    trong ``runs/`` thì không — tính lại từ dữ liệu đã lưu để mở lại một run
    cũ vẫn thấy chú thích, thay vì im lặng hiện thiếu.
    """
    if state.source_profiles:
        return state.source_profiles
    return lap_ho_so_nguon(
        state.sources,
        state.evidence,
        state.dependency_edges,
        cfg.report.domain_categories,
    )


def _dong_sse(payload: dict) -> str:
    return f"data: {json.dumps(payload, ensure_ascii=False)}\n\n"


__all__ = ["create_app"]
