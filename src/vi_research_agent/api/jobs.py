"""Sổ theo dõi các lần chạy pipeline đang thực thi — hậu thuẫn cho UI.

Vì sao cần lớp này: ``DeepResearchAgent.run()`` là đồng bộ và mất vài phút với
API thật, nên HTTP request không thể chờ nó. Client ``POST /api/runs`` để lấy
``run_id`` ngay, rồi theo dõi qua SSE.

Ba quyết định thiết kế, ghi lại vì chúng là chỗ dễ bị hỏi:

1. **Thread, không phải Celery/Redis.** Một broker là thêm một service phải
   dựng lúc bảo vệ luận văn, đổi lại một thứ duy nhất: chạy nhiều tiến trình.
   Pipeline này bị chặn bởi API bên ngoài (``max_steps``), không bởi CPU, nên
   thread là đủ. Đánh đổi thật: restart tiến trình là mất job đang chạy — chấp
   nhận được vì kết quả đã xong luôn nằm trên đĩa ở ``runs/``.

2. **Sự kiện được LƯU LẠI, không chỉ phát đi.** Mỗi job giữ danh sách sự kiện
   đã phát. Client mở tab muộn (hoặc F5 giữa đường) vẫn nhận được đủ các bước
   đã xong; nếu chỉ stream từ lúc kết nối thì mở muộn là mất trắng phần đầu và
   giao diện hiện một lần chạy "không có bước nào".

3. **``agent_factory`` được tiêm vào.** Cùng quy ước với phần còn lại của repo
   (xem ``DeepResearchAgent.__init__``): test dựng được job thật với tác tử
   giả lập, không cần API key cũng không cần mạng.
"""
from __future__ import annotations

import threading
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from queue import Empty, Queue
from typing import Any, Callable, Iterator, Optional

from ..config import AppConfig
from ..models.schemas import PipelineState
from ..pipeline.progress import StepProgress
from ..llm.nhat_ky import NhatKyLLM
from ..pipeline.run_logger import save_run_do_dang, make_run_id, save_run
from .trang_thai import SoTrangThai, bay_gio

TrangThaiJob = str  # "running" | "done" | "failed"

_SENTINEL = object()
"""Đặt vào hàng đợi khi job kết thúc, để vòng lặp SSE biết dừng thay vì chờ mãi."""


@dataclass
class Job:
    """Một lần chạy đang được theo dõi."""

    run_id: str
    query: str
    created_at: str
    status: TrangThaiJob = "running"
    events: list[dict] = field(default_factory=list)
    error: Optional[str] = None
    run_path: Optional[str] = None
    gian_doan: bool = False
    """Server dừng khi job đang chạy (chỉ có ở job nạp lại từ tệp trạng thái)."""

    _queues: list[Queue] = field(default_factory=list, repr=False)
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False)

    def phat(self, payload: dict) -> None:
        """Lưu sự kiện rồi đẩy tới mọi client đang nghe.

        Gắn mốc thời gian ``at``: tệp trạng thái và bảng ``step_event`` cần
        biết bước nào bắt đầu/kết thúc lúc nào; UI bỏ qua trường thừa.
        """
        payload = {"at": bay_gio(), **payload}
        with self._lock:
            self.events.append(payload)
            queues = list(self._queues)
        for q in queues:
            q.put(payload)

    def dang_ky(self) -> tuple[Queue, list[dict]]:
        """Client mới vào: trả hàng đợi riêng + toàn bộ sự kiện đã phát.

        Lấy hai thứ này trong CÙNG một lần giữ lock, nếu không thì sự kiện phát
        ra đúng khoảng giữa hai lệnh sẽ bị mất hoặc bị nhận hai lần.
        """
        q: Queue = Queue()
        with self._lock:
            da_co = list(self.events)
            self._queues.append(q)
            ket_thuc = self.status != "running"
        if ket_thuc:
            q.put(_SENTINEL)
        return q, da_co

    def ban_ghi(self) -> dict:
        """Ảnh chụp đầy đủ để lưu bền (``SoTrangThai``)."""
        with self._lock:
            return {
                "run_id": self.run_id,
                "query": self.query,
                "created_at": self.created_at,
                "status": self.status,
                "error": self.error,
                "gian_doan": self.gian_doan,
                "events": list(self.events),
            }

    def huy_dang_ky(self, q: Queue) -> None:
        with self._lock:
            if q in self._queues:
                self._queues.remove(q)

    def ket_thuc(
        self,
        status: TrangThaiJob,
        *,
        error: Optional[str] = None,
        run_path: Optional[Path] = None,
    ) -> None:
        with self._lock:
            self.status = status
            self.error = error
            self.run_path = str(run_path) if run_path else None
            queues = list(self._queues)
        for q in queues:
            q.put(_SENTINEL)


class JobRegistry:
    """Giữ các job trong bộ nhớ tiến trình và chạy chúng trên thread riêng."""

    def __init__(
        self,
        *,
        agent_factory: Callable[..., Any],
        config: AppConfig,
        runs_dir: Path,
        so_trang_thai: Optional[SoTrangThai] = None,
    ) -> None:
        self._agent_factory = agent_factory
        self._config = config
        self._runs_dir = Path(runs_dir)
        self._jobs: dict[str, Job] = {}
        self._lock = threading.Lock()
        # Lưu bền trạng thái + tiến độ từng bước (api/trang_thai.py). Dọn dẹp
        # MỘT lần lúc khởi tạo: run còn "running" trong tệp nghĩa là thread chạy
        # nó đã chết cùng tiến trình trước.
        self.trang_thai = so_trang_thai or SoTrangThai(self._runs_dir)
        self.trang_thai.don_dep_khi_khoi_dong()

    def get(self, run_id: str) -> Optional[Job]:
        with self._lock:
            return self._jobs.get(run_id)

    def tat_ca(self) -> list[Job]:
        with self._lock:
            return list(self._jobs.values())

    def submit(self, query: str) -> Job:
        job = Job(
            run_id=make_run_id(),
            query=query,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
        with self._lock:
            self._jobs[job.run_id] = job
        self.trang_thai.ghi(job.ban_ghi())
        threading.Thread(target=self._chay, args=(job,), daemon=True).start()
        return job

    def _chay(self, job: Job) -> None:
        def on_step(event: StepProgress) -> None:
            job.phat(event.to_dict())
            self.trang_thai.ghi(job.ban_ghi())

        try:
            agent = self._agent_factory(on_step=on_step)
            # Agent giả lập trong test không có phương thức này.
            if hasattr(agent, "bat_nhat_ky_llm"):
                agent.bat_nhat_ky_llm(
                    NhatKyLLM.cho_run(self._runs_dir, job.run_id), job.run_id
                )
            state: PipelineState = agent.run(job.query)
        except Exception as exc:  # noqa: BLE001 — lỗi phải tới được UI
            # Không ghi runs/ khi vỡ: file trong runs/ được dùng làm dữ liệu
            # tái lập thực nghiệm, ghi một state dở dang vào đó sẽ làm nhiễu
            # phần đánh giá. Phần đã làm vào runs/do_dang/ (không bị quét).
            dang_chay = getattr(locals().get("agent"), "trang_thai_dang_chay", None)
            if isinstance(dang_chay, PipelineState):
                try:
                    save_run_do_dang(
                        dang_chay, self._config, self._runs_dir, run_id=job.run_id, exc=exc
                    )
                except Exception:  # noqa: BLE001 — lưu hỏng không được che lỗi gốc
                    pass
            job.ket_thuc("failed", error=f"{type(exc).__name__}: {exc}"[:1000])
            self.trang_thai.ghi(job.ban_ghi())
            return

        try:
            path = save_run(
                state, self._config, self._runs_dir, run_id=job.run_id, events=job.ban_ghi()["events"]
            )
        except Exception as exc:  # noqa: BLE001
            # Trước đây lỗi ở đây làm thread chết mà job vẫn "running" mãi:
            # UI quay vòng vô hạn. Phần đã làm vẫn cứu được vào runs/do_dang/.
            try:
                save_run_do_dang(state, self._config, self._runs_dir, run_id=job.run_id, exc=exc)
            except Exception:  # noqa: BLE001
                pass
            job.ket_thuc("failed", error=f"Không lưu được kết quả: {type(exc).__name__}: {exc}"[:1000])
            self.trang_thai.ghi(job.ban_ghi())
            return
        job.ket_thuc("done", run_path=path)
        # Đồng bộ trạng thái "done" (CSDL) TRƯỚC khi xoá tệp: runs/<id>.json đã
        # mang danh sách sự kiện nên tệp trạng thái không còn cần.
        self.trang_thai.ghi(job.ban_ghi())
        self.trang_thai.xoa(job.run_id)

    def theo_doi(self, job: Job, *, nhip: float = 15.0) -> Iterator[Optional[dict]]:
        """Sinh các sự kiện của job: phát lại phần đã có rồi chờ phần mới.

        Cứ ``nhip`` giây không có sự kiện thì sinh ``None`` — nơi gọi đổi thành
        dòng chú thích SSE (heartbeat) để proxy/trình duyệt không coi kết nối
        im lặng là đã chết. Bản trước thoát sau 300 s không có sự kiện và gửi
        ``end`` với status "running": lần chạy thật 17/10/2026 có đoạn im lặng
        ~210 s ở bước 2, chỉ cần chậm hơn một chút là UI tắt "Đang chạy" và
        không bao giờ cập nhật nữa. Nay chỉ dừng khi job thật sự kết thúc.

        Sự kiện cuối luôn là ``{"type": "end", ...}``.
        """
        q, da_co = job.dang_ky()
        try:
            for payload in da_co:
                yield payload
            while True:
                try:
                    item = q.get(timeout=nhip)
                except Empty:
                    yield None
                    continue
                if item is _SENTINEL:
                    break
                yield item
        finally:
            job.huy_dang_ky(q)
        yield {
            "type": "end",
            "status": job.status,
            "error": job.error,
            "run_id": job.run_id,
        }
