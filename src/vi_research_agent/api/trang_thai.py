"""Lưu BỀN trạng thái và tiến độ từng bước của mỗi lần chạy qua API.

Vì sao cần (17/10/2026): ``JobRegistry`` chỉ giữ job trong RAM. Server tắt
hoặc ``--reload`` giữa một lần chạy 15 phút thì lần chạy đó biến mất khỏi lịch
sử — không còn dấu vết là đã chạy, tới bước nào, hỏng ở đâu. Mục tiêu: bấm lại
vào một ``run_id`` bất kỳ lúc nào cũng ra đúng tiến độ của nó, kể cả sau khi
server khởi động lại.

Hai nơi lưu, vai trò khác nhau:

* **Tệp** ``runs/dang_chay/<run_id>.json`` — nguồn sự thật, luôn bật. Ghi
  nguyên tử (tệp tạm + ``os.replace``) sau MỖI sự kiện bước, nên server chết
  lúc nào thì tệp vẫn là một JSON hợp lệ của lần ghi gần nhất. Thư mục con chứ
  không phải ``runs/``: ``runs/*.json`` là dữ liệu thực nghiệm mà
  ``import_run.py`` và tab lịch sử quét; trạng thái dở dang không được lẫn vào.
  Chạy xong thì tệp này bị xoá — ``runs/<run_id>.json`` (đã mang theo danh
  sách sự kiện) thay vai trò của nó.
* **CSDL** (bảng ``run`` + ``step_event``) — bản sao, chỉ khi server được bật
  với ``VRA_DATABASE_URL``. Ghi trên MỘT thread nền riêng, mọi lỗi chỉ cảnh
  báo: MySQL tắt hoặc chậm không được làm chậm hay làm hỏng lần chạy — lần
  chạy gọi ``on_step`` đồng bộ, nên ghi CSDL ngay trong đó thì một lần kết nối
  treo là pipeline treo theo.

Không làm ở đây: CHẠY TIẾP một lần chạy bị gián đoạn (cần checkpoint toàn bộ
state sau mỗi bước — "mức C", để sau). Lần chạy bị gián đoạn được đánh dấu
``failed`` + ``gian_doan=True`` kèm bước đang dở, để UI hiện đúng thay vì im.
"""
from __future__ import annotations

import json
import logging
import os
import threading
from datetime import datetime, timezone
from pathlib import Path
from queue import Queue
from typing import Any, Optional

logger = logging.getLogger(__name__)

THU_MUC_DANG_CHAY = "dang_chay"


def bay_gio() -> str:
    return datetime.now(timezone.utc).isoformat()


def buoc_dang_do(events: list[dict]) -> Optional[dict]:
    """Sự kiện ``started`` gần nhất chưa có ``done``/``failed`` tương ứng."""
    mo: dict[int, dict] = {}
    for e in events:
        so = e.get("step")
        if so is None:
            continue
        if e.get("state") == "started":
            mo[so] = e
        else:
            mo.pop(so, None)
    if not mo:
        return None
    return max(mo.values(), key=lambda e: e.get("at") or "")


class SoTrangThai:
    """Kho tệp ``runs/dang_chay/``. An toàn khi gọi từ nhiều thread."""

    def __init__(self, runs_dir: Path, *, dong_bo_db: Optional["DongBoDB"] = None) -> None:
        self.thu_muc = Path(runs_dir) / THU_MUC_DANG_CHAY
        self._runs_dir = Path(runs_dir)
        self._lock = threading.Lock()
        self._db = dong_bo_db

    def _duong_dan(self, run_id: str) -> Path:
        return self.thu_muc / f"{run_id}.json"

    def ghi(self, ban_ghi: dict[str, Any]) -> None:
        """Ghi đè trạng thái một lần chạy. Lỗi đĩa chỉ cảnh báo — mất một lần
        lưu trạng thái không được làm vỡ lần chạy đang tốn tiền API."""
        ban_ghi = {**ban_ghi, "updated_at": bay_gio()}
        dich = self._duong_dan(ban_ghi["run_id"])
        try:
            with self._lock:
                self.thu_muc.mkdir(parents=True, exist_ok=True)
                tam = dich.with_suffix(".json.tmp")
                tam.write_text(json.dumps(ban_ghi, ensure_ascii=False), encoding="utf-8")
                os.replace(tam, dich)
        except OSError as exc:
            logger.warning("Không lưu được trạng thái %s: %s", ban_ghi["run_id"], exc)
        if self._db is not None:
            self._db.gui(ban_ghi)

    def doc(self, run_id: str) -> Optional[dict]:
        p = self._duong_dan(run_id)
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return None

    def tat_ca(self) -> list[dict]:
        if not self.thu_muc.is_dir():
            return []
        ra = []
        for p in self.thu_muc.glob("*.json"):
            d = self.doc(p.stem)
            if d is not None:
                ra.append(d)
        return ra

    def xoa(self, run_id: str) -> None:
        try:
            self._duong_dan(run_id).unlink(missing_ok=True)
        except OSError as exc:
            logger.warning("Không xoá được tệp trạng thái %s: %s", run_id, exc)

    def don_dep_khi_khoi_dong(self) -> list[str]:
        """Gọi MỘT lần khi server khởi động. Trả về các run bị đánh dấu gián đoạn.

        * ``running`` mà tiến trình này mới khởi động ⇒ thread chạy nó đã chết
          cùng tiến trình cũ ⇒ đánh dấu ``failed`` + ``gian_doan``.
        * Đã có ``runs/<id>.json`` ⇒ server chết đúng giữa lúc lưu kết quả và
          lúc xoá tệp trạng thái ⇒ kết quả là thật, xoá tệp trạng thái.
        """
        gian_doan = []
        for d in self.tat_ca():
            rid = d.get("run_id")
            if not rid:
                continue
            if (self._runs_dir / f"{rid}.json").is_file():
                self.xoa(rid)
                continue
            if d.get("status") == "running":
                dang = buoc_dang_do(d.get("events") or [])
                o_dau = (
                    f" khi đang ở bước {dang.get('step')} ({dang.get('label')})" if dang else ""
                )
                d.update(
                    status="failed",
                    gian_doan=True,
                    error=f"Bị gián đoạn: server dừng{o_dau}. Phần đã làm không chạy tiếp được.",
                )
                self.ghi(d)
                gian_doan.append(rid)
        if gian_doan:
            logger.warning("%d lần chạy bị gián đoạn do server dừng: %s", len(gian_doan), gian_doan)
        return gian_doan


class DongBoDB:
    """Sao trạng thái sang bảng ``run`` + ``step_event``, trên một thread nền.

    Chỉ giữ bản ghi MỚI NHẤT của mỗi run trong hàng đợi đã đủ: mỗi bản ghi là
    ảnh chụp đầy đủ (trạng thái + mọi sự kiện), nên ghi đè bản cũ là đúng.
    """

    def __init__(self, url: str) -> None:
        self._url = url
        self._q: Queue = Queue()
        self._engine = None
        self._da_canh_bao = False
        threading.Thread(target=self._vong, daemon=True, name="dong-bo-db").start()

    @classmethod
    def tu_env(cls) -> Optional["DongBoDB"]:
        url = os.environ.get("VRA_DATABASE_URL")
        return cls(url) if url else None

    def gui(self, ban_ghi: dict) -> None:
        self._q.put(json.loads(json.dumps(ban_ghi)))  # bản sao, không chia sẻ dict

    def cho_ghi_xong(self, timeout: float = 5.0) -> None:
        """Cho test: chờ hàng đợi rỗng."""
        xong = threading.Event()
        self._q.put(xong)
        xong.wait(timeout)

    def _vong(self) -> None:
        while True:
            item = self._q.get()
            if isinstance(item, threading.Event):
                item.set()
                continue
            try:
                self._ghi(item)
            except Exception as exc:  # noqa: BLE001 — CSDL hỏng không được chạm tới lần chạy
                if not self._da_canh_bao:
                    logger.warning("Không ghi được trạng thái vào CSDL (%s) — chỉ lưu tệp.", exc)
                    self._da_canh_bao = True
                self._engine = None  # thử kết nối lại ở lần sau

    def _ghi(self, d: dict) -> None:
        from sqlalchemy import delete

        from ..db import models as m
        from ..db.session import make_engine, session_scope

        if self._engine is None:
            self._engine = make_engine(self._url)
        trang_thai = "interrupted" if d.get("gian_doan") else d.get("status", "running")
        with session_scope(self._engine) as s:
            run = s.get(m.Run, d["run_id"])
            if run is None:
                run = m.Run(run_id=d["run_id"])
                s.add(run)
            elif run.imported_at is not None:
                # Đã được import_run.py nạp đủ: bản đó đầy đủ hơn, không ghi đè.
                return
            run.query = d.get("query", "")
            run.status = trang_thai
            run.error = d.get("error")
            run.saved_at = _ts(d.get("created_at"))
            s.flush()
            s.execute(delete(m.StepEvent).where(m.StepEvent.run_id == d["run_id"]))
            for i, row in enumerate(dong_step_event(d.get("events") or [])):
                s.add(m.StepEvent(id=f"{d['run_id']}-{i}", run_id=d["run_id"], **row))
        self._da_canh_bao = False


def dong_step_event(events: list[dict]) -> list[dict]:
    """Gộp ``started`` + ``done/failed`` thành một dòng mỗi lượt chạy bước.

    Bước 2–3 chạy lại ở mỗi vòng nghiên cứu, nên một bước có thể có nhiều dòng.
    Dùng chung cho đồng bộ trực tiếp và cho ``import_run.py``.
    """
    dong: list[dict] = []
    mo: dict[int, dict] = {}
    for e in events:
        so = e.get("step")
        if so is None:
            continue
        if e.get("state") == "started":
            r = {
                "step_no": so,
                "ten": (e.get("label") or e.get("code") or "")[:128],
                "trang_thai": "running",
                "started_at": _ts(e.get("at")),
                "finished_at": None,
                "stats": None,
            }
            mo[so] = r
            dong.append(r)
        else:
            r = mo.pop(so, None)
            if r is None:
                continue
            r["trang_thai"] = e.get("state") or ""
            r["finished_at"] = _ts(e.get("at"))
            r["stats"] = e.get("stats") or (
                {"error": e["error"]} if e.get("error") else None
            )
    return dong


def _ts(s: Optional[str]) -> Optional[datetime]:
    if not s:
        return None
    try:
        t = datetime.fromisoformat(s)
    except ValueError:
        return None
    # Cột DATETIME không múi giờ: quy về UTC naive, cùng quy ước với importer.
    return t.astimezone(timezone.utc).replace(tzinfo=None) if t.tzinfo else t
