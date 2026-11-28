"""Test lớp HTTP API — dùng tác tử giả lập, không cần API key hay mạng.

Trọng tâm là hai chỗ dễ sai mà lỗi KHÔNG lộ ra khi demo nhanh:

1. **Phát lại sự kiện SSE.** Client mở tab muộn hoặc F5 giữa đường phải nhận
   được cả các bước đã xong. Nếu chỉ stream từ lúc kết nối thì lúc demo bằng
   dữ liệu giả (chạy xong trong 50ms) giao diện sẽ hiện một lần chạy "không có
   bước nào" — và với API thật thì lỗi này ẩn đi vì pipeline chạy chậm hơn
   người bấm.
2. **Lần chạy vỡ không được ghi vào ``runs/``.** ``runs/`` là dữ liệu tái lập
   thực nghiệm; một state dở dang lẫn vào đó sẽ làm nhiễu phần đánh giá.
"""
from __future__ import annotations

import json
import time

import pytest
from fastapi.testclient import TestClient

from vi_research_agent.api.app import create_app
from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import (
    BilingualReport,
    CitedStatement,
    DependencyEdge,
    DependencySignal,
    EvidenceCluster,
    EvidenceMetrics,
    ExtractedEvidence,
    PipelineState,
    ResearchPlan,
    Source,
    SubQuery,
)
from vi_research_agent.pipeline.progress import StepProgress

_QUERY = "Tác động của CBAM đến xuất khẩu thép Việt Nam"


def _chi_so(ev_a_id: str, ev_b_id: str) -> EvidenceMetrics:
    """2 nguồn đăng lại nhau -> 1 cụm -> EEC = 1.0, IR = 0.5."""
    return EvidenceMetrics(
        claim_id="c1",
        raw_source_count=2,
        effective_evidence_count=1.0,
        independence_ratio=0.5,
        clusters=[
            EvidenceCluster(
                claim_id="c1",
                evidence_ids=[ev_a_id, ev_b_id],
                representative_evidence_id=ev_a_id,
                average_pairwise_weight=1.0,
            )
        ],
    )


def _state_mau() -> PipelineState:
    nguon_a = Source(url="https://a.vn", raw_text="Bài gốc.")
    nguon_b = Source(url="https://b.vn", raw_text="Bài đăng lại.")
    ev_a = ExtractedEvidence(source_id=nguon_a.id, claim_id="c1", quote="Giảm 8,18%.")
    ev_b = ExtractedEvidence(source_id=nguon_b.id, claim_id="c1", quote="Giảm 8,18%.")
    return PipelineState(
        plan=ResearchPlan(
            original_query=_QUERY, sub_queries=[SubQuery(text="CBAM là gì", priority=1)]
        ),
        sources=[nguon_a, nguon_b],
        evidence=[ev_a, ev_b],
        dependency_edges=[
            DependencyEdge(
                source_a=ev_a.id,
                source_b=ev_b.id,
                signal=DependencySignal.REPUBLISH_OR_SYNDICATION,
                weight=1.0,
                detail="cosine=1.000",
            )
        ],
        metrics=[_chi_so(ev_a.id, ev_b.id)],
        report=BilingualReport(
            query=_QUERY,
            statements=[
                CitedStatement(
                    claim_id="c1",
                    text_vi="Xuất khẩu thép giảm 8,18%.",
                    text_en="Steel exports fell 8.18%.",
                    source_urls=["https://a.vn", "https://b.vn"],
                )
            ],
            summary_vi="Tóm tắt.",
            summary_en="Summary.",
            evidence_metrics=[_chi_so(ev_a.id, ev_b.id)],
        ),
        steps_taken=6,
    )


class _AgentGiaLap:
    """Phát đúng dãy sự kiện như tác tử thật rồi trả về state dựng sẵn."""

    def __init__(self, on_step=None, loi: Exception | None = None) -> None:
        self.on_step = on_step
        self._loi = loi

    def run(self, query: str) -> PipelineState:
        for buoc, ma in enumerate(
            ["planning", "search", "extraction", "merging", "evaluation", "report"], 1
        ):
            if self.on_step:
                self.on_step(StepProgress(step=buoc, code=ma, label=f"Bước {buoc}", state="started"))
            if self._loi is not None and ma == "search":
                raise self._loi
            if self.on_step:
                self.on_step(
                    StepProgress(
                        step=buoc, code=ma, label=f"Bước {buoc}", state="done",
                        stats={"so_nguon": 2},
                    )
                )
        return _state_mau()


def _client(tmp_path, *, loi: Exception | None = None) -> TestClient:
    load_config.cache_clear()
    app = create_app(
        agent_factory=lambda *, on_step=None: _AgentGiaLap(on_step=on_step, loi=loi),
        config=load_config(),
        runs_dir=tmp_path / "runs",
    )
    return TestClient(app)


def _cho_xong(client: TestClient, run_id: str, *, timeout: float = 5.0) -> dict:
    """Job chạy trên thread riêng nên phải chờ; không sleep cố định."""
    han = time.monotonic() + timeout
    while time.monotonic() < han:
        r = client.get(f"/api/runs/{run_id}")
        if r.status_code == 200 and r.json().get("status") in ("done", "failed"):
            return r.json()
        time.sleep(0.02)
    pytest.fail(f"run {run_id} không kết thúc trong {timeout}s")


def _doc_sse(text: str) -> list[dict]:
    return [
        json.loads(line[len("data: "):])
        for line in text.splitlines()
        if line.startswith("data: ")
    ]


def test_post_runs_tra_202_va_run_id_ngay(tmp_path):
    client = _client(tmp_path)
    r = client.post("/api/runs", json={"query": _QUERY})
    assert r.status_code == 202
    assert r.json()["run_id"]
    assert r.json()["status"] == "running"


def test_run_xong_thi_ghi_file_va_tra_state_day_du(tmp_path):
    client = _client(tmp_path)
    run_id = client.post("/api/runs", json={"query": _QUERY}).json()["run_id"]

    payload = _cho_xong(client, run_id)

    assert payload["status"] == "done"
    assert payload["state"]["report"]["query"] == _QUERY
    assert payload["model_versions"]["embedding_model"]
    assert (tmp_path / "runs" / f"{run_id}.json").is_file()


def test_sse_phat_lai_su_kien_cho_client_ket_noi_muon(tmp_path):
    """Ca quan trọng nhất: kết nối SAU khi job đã xong vẫn phải thấy đủ 6 bước."""
    client = _client(tmp_path)
    run_id = client.post("/api/runs", json={"query": _QUERY}).json()["run_id"]
    _cho_xong(client, run_id)

    events = _doc_sse(client.get(f"/api/runs/{run_id}/events").text)

    assert [(e["step"], e["state"]) for e in events if "step" in e] == [
        (buoc, tt) for buoc in range(1, 7) for tt in ("started", "done")
    ]
    assert events[-1] == {"type": "end", "status": "done", "error": None, "run_id": run_id}


def test_tab_lich_su_hien_chi_so_tom_tat(tmp_path):
    client = _client(tmp_path)
    run_id = client.post("/api/runs", json={"query": _QUERY}).json()["run_id"]
    _cho_xong(client, run_id)

    dong = client.get("/api/runs").json()["runs"]

    assert len(dong) == 1
    assert dong[0]["run_id"] == run_id
    assert dong[0]["query"] == _QUERY
    assert dong[0]["so_nguon"] == 2
    assert dong[0]["so_canh_phu_thuoc"] == 1
    assert dong[0]["eec_trung_binh"] == 1.0


def test_run_vo_bao_loi_va_khong_ghi_vao_runs(tmp_path):
    client = _client(tmp_path, loi=RuntimeError("Tavily trả 429"))
    run_id = client.post("/api/runs", json={"query": _QUERY}).json()["run_id"]

    payload = _cho_xong(client, run_id)

    assert payload["status"] == "failed"
    assert "Tavily trả 429" in payload["error"]
    assert payload["state"] is None
    assert not (tmp_path / "runs" / f"{run_id}.json").exists()
    # Vẫn phải hiện trong tab lịch sử, nếu không thì một lần chạy tốn token mà
    # vỡ sẽ biến mất không dấu vết.
    dong = client.get("/api/runs").json()["runs"]
    assert [d["status"] for d in dong] == ["failed"]


def test_sse_bao_dung_buoc_vo(tmp_path):
    client = _client(tmp_path, loi=RuntimeError("Tavily trả 429"))
    run_id = client.post("/api/runs", json={"query": _QUERY}).json()["run_id"]
    _cho_xong(client, run_id)

    events = _doc_sse(client.get(f"/api/runs/{run_id}/events").text)

    assert [(e["step"], e["state"]) for e in events if "step" in e] == [
        (1, "started"), (1, "done"), (2, "started")
    ]
    assert events[-1]["status"] == "failed"


def test_export_markdown_dung_lai_bo_ket_xuat(tmp_path):
    client = _client(tmp_path)
    run_id = client.post("/api/runs", json={"query": _QUERY}).json()["run_id"]
    _cho_xong(client, run_id)

    md = client.get(f"/api/runs/{run_id}/export.md").text

    # Cạnh nhận định: nói bằng lời. Ký hiệu và số đầy đủ: ở phụ lục.
    assert "nguồn độc lập" in md.split("## Phụ lục")[0]
    phu_luc = md.split("## Phụ lục — cách đo độ độc lập")[1]
    assert "1.00" in phu_luc and "0.50" in phu_luc
    # Trích dẫn nhóm theo cụm: 2 nguồn đăng lại nhau phải hiện là MỘT bằng chứng.
    assert "[1≡2]" in md


def test_run_id_khong_hop_le_bi_chan(tmp_path):
    client = _client(tmp_path)
    r = client.get("/api/runs/..%2F..%2Fetc%2Fpasswd")
    assert r.status_code in (400, 404)


def test_run_khong_ton_tai_tra_404(tmp_path):
    client = _client(tmp_path)
    assert client.get("/api/runs/20250101T000000Z-deadbeef").status_code == 404


def test_api_ghep_dung_voi_orchestrator_that(tmp_path, monkeypatch):
    """Các test trên đều stub tác tử, nên không ca nào bắt được lệch chữ ký giữa
    ``agent_factory(on_step=...)`` và ``DeepResearchAgent.__init__``. Ca này dựng
    tác tử THẬT (chỉ LLM/search/embedding là giả lập) đi qua đúng đường HTTP."""
    from fakes import FakeEmbeddingModel, FakeLLMClient, FakeSearchProvider

    from vi_research_agent.models.schemas import SourceLanguage
    from vi_research_agent.pipeline.orchestrator import DeepResearchAgent
    from vi_research_agent.terminology.glossary import Glossary

    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    load_config.cache_clear()
    # Luồng tĩnh (một vòng) cho ca này: nó đo SỐ SỰ KIỆN và thứ tự bước,
    # nên nếu để vòng nghiên cứu chạy thì con số phụ thuộc vào việc dữ
    # liệu giả lập có phủ đủ nhánh hay không — đo sai thứ. Vòng lặp có
    # test riêng ở tests/test_vong_nghien_cuu.py.
    cfg = load_config().model_copy(deep=True)
    cfg.workflow_limits.max_search_rounds = 1
    # Pin single_pass: phản hồi giả lập ở tệp này viết theo định dạng của
    # đường một lượt; đường theo mục có test riêng (tests/test_report_sections.py).
    cfg.report.synthesis_mode = "single_pass"
    quote = "Xuất khẩu thép sang EU giảm 8,18% trong quý đầu."
    claim = "Xuất khẩu thép sang EU giảm sau CBAM."
    nguon = Source(
        url="https://vnexpress.net/thep-cbam",
        raw_text=f"Theo số liệu hải quan, {quote} Các doanh nghiệp đang điều chỉnh.",
        language=SourceLanguage.VI,
    )

    def factory(*, on_step=None):
        llm = FakeLLMClient(
            json_responses=[
                lambda _m, _s: {
                    "sub_queries": [{"text": "CBAM tác động thép", "priority": 1}],
                    "information_needs": ["số liệu xuất khẩu"],
                    "domain_hint": "kinh tế",
                },
                lambda m, _s: {"items": [{"sub_query_id": None, "claim": claim, "quote": quote}]},
                lambda m, _s: {
                    "statements": [
                        {"claim_id": cid, "text_vi": "Xuất khẩu thép giảm.", "text_en": "Exports fell."}
                        for cid in __import__("re").findall(r"\[claim_id=([\w-]+)\]", m[0].content)
                    ],
                    "summary_vi": "Tóm tắt.",
                    "summary_en": "Summary.",
                },
            ]
        )
        return DeepResearchAgent(
            config=cfg,
            report_llm=llm,
            # Cùng lý do với scholarly_provider: không tiêm thì bước 6 dựng
            # client chấm điểm thật từ cấu hình và test cần API key.
            scoring_llm=FakeLLMClient([{"ket_qua": []}]),
            search_provider=FakeSearchProvider(default=[nguon]),
            browser_fallback_provider=None,
            # None = tắt hẳn nhánh học thuật: nếu để mặc định thì bước 2 sẽ
            # gọi thật ra api.openalex.org, mất tính chất test chạy không cần
            # mạng.
            scholarly_provider=None,
            embedding_model=FakeEmbeddingModel(),
            glossary=Glossary(),
            on_step=on_step,
        )

    app = create_app(agent_factory=factory, config=cfg, runs_dir=tmp_path / "runs")
    client = TestClient(app)
    run_id = client.post("/api/runs", json={"query": _QUERY}).json()["run_id"]

    payload = _cho_xong(client, run_id, timeout=20.0)

    assert payload["status"] == "done", payload.get("error")
    assert payload["state"]["report"]["statements"], "báo cáo phải có ít nhất 1 câu"
    events = _doc_sse(client.get(f"/api/runs/{run_id}/events").text)
    assert [e["step"] for e in events if e.get("state") == "done"] == [1, 2, 3, 4, 5, 6]
