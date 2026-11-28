"""Trạng thái + tiến độ từng bước được lưu bền (api/trang_thai.py).

Kịch bản người dùng (17/10/2026): bấm lại vào một run_id bất kỳ lúc nào cũng ra
đúng tiến độ của nó — kể cả sau khi server khởi động lại giữa lần chạy.
"""
import json
import threading
import time

from fastapi.testclient import TestClient

from vi_research_agent.api.app import create_app
from vi_research_agent.api.trang_thai import DongBoDB, SoTrangThai, dong_step_event
from vi_research_agent.config import load_config
from vi_research_agent.pipeline.progress import StepProgress

import test_api as _ta


class _AgentChoBuoc3:
    """Chạy xong bước 1–2, rồi đứng ở bước 3 cho tới khi test cho đi tiếp."""

    def __init__(self, on_step, di_tiep: threading.Event, da_toi: threading.Event):
        self.on_step, self._di_tiep, self._da_toi = on_step, di_tiep, da_toi

    def run(self, query):
        for so, ma in enumerate(["planning", "search", "extraction", "merging", "evaluation", "report"], 1):
            self.on_step(StepProgress(step=so, code=ma, label=f"Bước {so}", state="started"))
            if so == 3:
                self._da_toi.set()
                assert self._di_tiep.wait(10)
            self.on_step(StepProgress(step=so, code=ma, label=f"Bước {so}", state="done", stats={"n": so}))
        return _ta._state_mau()


def _app(runs, factory, **kw):
    load_config.cache_clear()
    return TestClient(create_app(agent_factory=factory, config=load_config(), runs_dir=runs, **kw))


def _cho(dk, giay=5.0):
    han = time.monotonic() + giay
    while time.monotonic() < han:
        if dk():
            return True
        time.sleep(0.02)
    return False


def test_dang_chay_thi_tep_trang_thai_ghi_buoc_dang_do_va_xong_thi_xoa(tmp_path):
    runs = tmp_path / "runs"
    di_tiep, da_toi = threading.Event(), threading.Event()
    c = _app(runs, lambda *, on_step=None: _AgentChoBuoc3(on_step, di_tiep, da_toi))
    rid = c.post("/api/runs", json={"query": "CBAM?"}).json()["run_id"]
    assert da_toi.wait(5)

    tt = json.loads((runs / "dang_chay" / f"{rid}.json").read_text(encoding="utf-8"))
    assert tt["status"] == "running" and tt["query"] == "CBAM?"
    assert [(e["step"], e["state"]) for e in tt["events"]][-1] == (3, "started")
    assert all("at" in e for e in tt["events"])
    # Bấm vào run đang chạy: lịch sử + chi tiết ra đúng tiến độ.
    dong = next(d for d in c.get("/api/runs").json()["runs"] if d["run_id"] == rid)
    assert dong["status"] == "running" and dong["buoc_da_xong"] == 2

    di_tiep.set()
    _ta._cho_xong(c, rid)
    assert not (runs / "dang_chay" / f"{rid}.json").exists(), "xong thì tệp kết quả thay vai trò"
    ket_qua = json.loads((runs / f"{rid}.json").read_text(encoding="utf-8"))
    assert len(ket_qua["events"]) == 12, "dòng thời gian các bước đi theo tệp kết quả"
    assert len(c.get(f"/api/runs/{rid}").json()["events"]) == 12


def test_server_khoi_dong_lai_giua_chung_thi_run_hien_bi_gian_doan(tmp_path):
    """Mô phỏng server chết ở bước 3: tệp trạng thái còn 'running', không có
    thread nào chạy nó. Server mới phải hiện run đó, kèm bước đang dở."""
    runs = tmp_path / "runs"
    di_tiep, da_toi = threading.Event(), threading.Event()
    c1 = _app(runs, lambda *, on_step=None: _AgentChoBuoc3(on_step, di_tiep, da_toi))
    rid = c1.post("/api/runs", json={"query": "CBAM?"}).json()["run_id"]
    assert da_toi.wait(5)

    # "Khởi động lại": app mới, cùng thư mục runs, registry RAM rỗng.
    c2 = _app(runs, lambda *, on_step=None: None)
    dong = next(d for d in c2.get("/api/runs").json()["runs"] if d["run_id"] == rid)
    assert dong["status"] == "failed" and dong["gian_doan"] is True and dong["buoc_da_xong"] == 2

    ct = c2.get(f"/api/runs/{rid}").json()
    assert ct["status"] == "failed" and "bước 3 (Bước 3)" in ct["error"]
    assert [(e["step"], e["state"]) for e in ct["events"]][-1] == (3, "started")

    sse = _ta._doc_sse(c2.get(f"/api/runs/{rid}/events").text)
    assert len(sse) == 6 and sse[-1]["type"] == "end" and sse[-1]["status"] == "failed"
    di_tiep.set()  # giải phóng thread của app cũ


def test_run_vo_van_hien_sau_khi_khoi_dong_lai(tmp_path):
    runs = tmp_path / "runs"
    c1 = _ta._client(tmp_path, loi=RuntimeError("Tavily 503"))
    rid = c1.post("/api/runs", json={"query": "CBAM?"}).json()["run_id"]
    _ta._cho_xong(c1, rid)
    c2 = _app(runs, lambda *, on_step=None: None)
    ct = c2.get(f"/api/runs/{rid}").json()
    assert ct["status"] == "failed" and "Tavily 503" in ct["error"] and not ct["gian_doan"]


def test_luu_ket_qua_hong_thi_job_khong_treo_running(tmp_path, monkeypatch):
    def _hong(*a, **k):
        raise OSError("đĩa đầy")

    monkeypatch.setattr("vi_research_agent.api.jobs.save_run", _hong)
    c = _ta._client(tmp_path)
    rid = c.post("/api/runs", json={"query": "CBAM?"}).json()["run_id"]
    ct = _ta._cho_xong(c, rid)
    assert ct["status"] == "failed" and "đĩa đầy" in ct["error"]


def test_theo_doi_phat_nhip_khi_im_lang_va_khong_tu_cat(tmp_path):
    """Bản cũ thoát sau 300 s im lặng và gửi end status=running."""
    di_tiep, da_toi = threading.Event(), threading.Event()
    c = _app(tmp_path / "runs", lambda *, on_step=None: _AgentChoBuoc3(on_step, di_tiep, da_toi))
    reg = c.app.state.registry
    rid = c.post("/api/runs", json={"query": "q"}).json()["run_id"]
    assert da_toi.wait(5)
    gen = reg.theo_doi(reg.get(rid), nhip=0.02)
    thay = [next(gen) for _ in range(8)]
    assert None in thay[5:], "đứng ở bước 3: phải có nhịp heartbeat"
    di_tiep.set()
    cuoi = [x for x in gen if x is not None][-1]
    assert cuoi["type"] == "end" and cuoi["status"] == "done"


def test_dong_step_event_gop_theo_luot_chay_buoc():
    ev = [
        {"step": 2, "state": "started", "label": "Tìm", "at": "2026-10-17T09:00:00+00:00"},
        {"step": 2, "state": "done", "stats": {"so_nguon": 5}, "at": "2026-10-17T09:03:00+00:00"},
        {"step": 2, "state": "started", "label": "Tìm (vòng 2)", "at": "2026-10-17T09:05:00+00:00"},
        {"step": 2, "state": "failed", "error": "X", "at": "2026-10-17T09:06:00+00:00"},
        {"step": 3, "state": "started", "label": "Bóc", "at": "2026-10-17T09:07:00+00:00"},
    ]
    d = dong_step_event(ev)
    assert [(r["step_no"], r["trang_thai"]) for r in d] == [(2, "done"), (2, "failed"), (3, "running")]
    assert d[0]["stats"] == {"so_nguon": 5} and d[1]["stats"] == {"error": "X"}
    assert d[2]["finished_at"] is None and d[0]["started_at"].tzinfo is None


def test_dong_bo_db_ghi_run_va_step_event_roi_import_khong_mat(tmp_path):
    from sqlalchemy import select

    from vi_research_agent.db import models as m
    from vi_research_agent.db.importer import nap_tep
    from vi_research_agent.db.session import make_engine, session_scope, tao_bang

    url = f"sqlite:///{(tmp_path / 'db.sqlite').as_posix()}"
    eng = make_engine(url)
    tao_bang(eng)
    db = DongBoDB(url)
    c = _app(tmp_path / "runs", lambda *, on_step=None: _ta._AgentGiaLap(on_step=on_step), dong_bo_db=db)
    rid = c.post("/api/runs", json={"query": "CBAM?"}).json()["run_id"]
    _ta._cho_xong(c, rid)
    db.cho_ghi_xong()
    with session_scope(eng) as s:
        run = s.get(m.Run, rid)
        assert run.status == "done" and run.query == "CBAM?" and run.imported_at is None
        assert len(s.scalars(select(m.StepEvent).where(m.StepEvent.run_id == rid)).all()) == 6

    with session_scope(eng) as s:
        nap_tep(s, tmp_path / "runs" / f"{rid}.json")
    with session_scope(eng) as s:
        assert s.get(m.Run, rid).status == "succeeded"
        rows = s.scalars(select(m.StepEvent).where(m.StepEvent.run_id == rid)).all()
        assert len(rows) == 6 and all(r.trang_thai == "done" for r in rows)


def test_csdl_hong_khong_lam_hong_lan_chay(tmp_path):
    db = DongBoDB("mysql+pymysql://u:p@127.0.0.1:1/khong_co")
    c = _app(tmp_path / "runs", lambda *, on_step=None: _ta._AgentGiaLap(on_step=on_step), dong_bo_db=db)
    rid = c.post("/api/runs", json={"query": "CBAM?"}).json()["run_id"]
    assert _ta._cho_xong(c, rid)["status"] == "done"


def test_tep_trang_thai_mo_coi_cua_run_da_xong_bi_don(tmp_path):
    runs = tmp_path / "runs"
    st = SoTrangThai(runs)
    st.ghi({"run_id": "r1", "status": "running", "events": []})
    (runs / "r1.json").write_text("{}", encoding="utf-8")
    assert st.don_dep_khi_khoi_dong() == [] and st.doc("r1") is None
