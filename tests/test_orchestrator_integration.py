"""Test tích hợp: chạy DeepResearchAgent.run() end-to-end với LLM/Search/
Embedding giả lập — không cần API key thật, không cần internet.

Mục đích: xác nhận 6 bước LẮP RÁP ĐÚNG với nhau (id sinh ra ở bước trước
được bước sau tham chiếu đúng), khác với các test đơn vị theo từng bước vốn
chỉ kiểm tra logic nội bộ của một bước.
"""
from __future__ import annotations

import re

import pytest

from fakes import FakeEmbeddingModel, FakeLLMClient, FakeSearchProvider

from vi_research_agent.config import load_config
from vi_research_agent.models.schemas import Source, SourceLanguage, SourceType
from vi_research_agent.pipeline.orchestrator import DeepResearchAgent
from vi_research_agent.pipeline.step_budget import WorkflowLimitExceeded
from vi_research_agent.terminology.glossary import Glossary

_QUOTE_A = "Thuế carbon có thể làm giảm 10% lượng thép xuất khẩu sang EU."
_QUOTE_B = "Ngành thép trong nước dự kiến chịu thêm chi phí khoảng 200 triệu USD mỗi năm."


def _planning_response(_messages, _system):
    return {
        "sub_queries": [
            {"text": "chính sách thuế carbon CBAM của EU", "priority": 1},
            {"text": "tác động đến ngành thép Việt Nam", "priority": 2},
        ],
        "information_needs": ["số liệu xuất khẩu thép"],
        "domain_hint": "kinh tế và chính sách",
    }


def _extraction_response_factory(quote: str, claim_text: str):
    def _respond(messages, _system):
        prompt = messages[0].content
        match = re.search(r"id=([\w-]+):", prompt)
        sub_query_id = match.group(1) if match else None
        return {"items": [{"sub_query_id": sub_query_id, "claim": claim_text, "quote": quote}]}

    return _respond


def _report_response(messages, _system):
    prompt = messages[0].content
    claim_ids = re.findall(r"\[claim_id=([\w-]+)\]", prompt)
    statements = [
        {"claim_id": cid, "text_vi": f"Diễn giải tiếng Việt {i}.", "text_en": f"English statement {i}."}
        for i, cid in enumerate(claim_ids)
    ]
    return {
        "statements": statements,
        "summary_vi": "Tóm tắt tổng thể bằng tiếng Việt.",
        "summary_en": "Overall summary in English.",
    }


def _cau_hinh_mot_vong():
    cfg = load_config().model_copy(deep=True)
    cfg.workflow_limits.max_search_rounds = 1
    # Pin single_pass: phản hồi giả lập ở tệp này viết theo định dạng của
    # đường một lượt; đường theo mục có test riêng (tests/test_report_sections.py).
    cfg.report.synthesis_mode = "single_pass"
    return cfg


def _build_agent(
    llm,
    search_provider,
    *,
    config=None,
    embedding_model=None,
    on_step=None,
    scholarly_provider=None,
    scoring_llm=None,
):
    return DeepResearchAgent(
        # Mặc định LUỒNG TĨNH (một vòng): các ca trong tệp này đo dây nối và số
        # sự kiện, nên để vòng nghiên cứu chạy thì kết quả phụ thuộc việc dữ
        # liệu giả lập có phủ đủ nhánh hay không — đo sai thứ. Vòng lặp có test
        # riêng ở tests/test_vong_nghien_cuu.py.
        config=config or _cau_hinh_mot_vong(),
        report_llm=llm,
        # Tiêm sẵn model chấm điểm vì lý do giống scholarly_provider: để mặc
        # định thì bước 6 dựng client thật từ cấu hình llm.scoring và test
        # cần API key. Mặc định ở đây là "không phát hiện bất đồng nào".
        scoring_llm=scoring_llm or FakeLLMClient([{"ket_qua": []}]),
        search_provider=search_provider,
        browser_fallback_provider=None,
        # Mặc định None = tắt hẳn nhánh học thuật: nếu để mặc định của
        # DeepResearchAgent thì bước 2 sẽ gọi thật ra api.openalex.org, mất
        # tính chất test chạy không cần mạng.
        scholarly_provider=scholarly_provider,
        embedding_model=embedding_model or FakeEmbeddingModel(),
        glossary=Glossary(),
        on_step=on_step,
    )


def _agent_chay_duoc(on_step=None, search_provider=None):
    """Bộ giả lập tối thiểu đủ để pipeline đi hết 6 bước."""
    source = Source(
        url="https://a.vn",
        raw_text=f"Báo cáo cho biết {_QUOTE_A} trong năm nay.",
        language=SourceLanguage.VI,
    )
    llm = FakeLLMClient(
        json_responses=[
            _planning_response,
            _extraction_response_factory(_QUOTE_A, "Thuế carbon làm giảm xuất khẩu thép."),
            _extraction_response_factory(_QUOTE_A, "Thuế carbon làm giảm xuất khẩu thép."),
            _report_response,
        ]
    )
    return _build_agent(
        llm,
        search_provider if search_provider is not None else FakeSearchProvider(default=[source]),
        on_step=on_step,
    )


def test_full_pipeline_wires_ids_correctly_end_to_end(monkeypatch):
    # underthesea không nhất thiết cài trong môi trường chạy test thuần thuật
    # toán — giả lập tách từ để test tích hợp này không phụ thuộc nó (việc
    # tách từ tiếng Việt thật đã có unit test riêng nếu underthesea được cài).
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    load_config.cache_clear()
    claim_text_a = "Thuế carbon làm giảm ~10% xuất khẩu thép sang EU."
    claim_text_b = "Ngành thép chịu thêm ~200 triệu USD chi phí/năm."
    source_a = Source(
        url="https://a.vn",
        raw_text=f"Theo phân tích, {_QUOTE_A} Đây là ước tính sơ bộ.",
        language=SourceLanguage.VI,
    )
    source_b = Source(
        url="https://b.vn",
        raw_text=f"Báo cáo ngành cho biết {_QUOTE_B} trong giai đoạn đầu.",
        language=SourceLanguage.VI,
    )
    llm = FakeLLMClient(
        json_responses=[
            _planning_response,
            _extraction_response_factory(_QUOTE_A, claim_text_a),
            _extraction_response_factory(_QUOTE_B, claim_text_b),
            _report_response,
        ]
    )
    search_provider = FakeSearchProvider(default=[source_a, source_b])
    # Vector TRỰC GIAO cố định cho 2 claim_text khác nhau — tránh test bị
    # flaky do hash() chuỗi trong Python bị ngẫu nhiên hoá theo tiến trình
    # (PYTHONHASHSEED), vốn ảnh hưởng vector mặc định của FakeEmbeddingModel.
    embedding_model = FakeEmbeddingModel(
        vector_for_text={claim_text_a: [1.0, 0.0], claim_text_b: [0.0, 1.0]}
    )

    agent = _build_agent(llm, search_provider, embedding_model=embedding_model)
    state = agent.run("Tác động của chính sách thuế carbon đến ngành thép Việt Nam")

    # Bước 1
    assert state.plan is not None
    assert len(state.plan.sub_queries) == 2

    # Bước 2 — nguồn được thu thập và khử trùng đúng
    assert {s.url for s in state.sources} == {"https://a.vn", "https://b.vn"}

    # Bước 3 — mỗi nguồn sinh ra đúng 1 bằng chứng, gắn đúng claim
    assert len(state.evidence) == 2
    assert len(state.claims) == 2  # 2 nhận định khác hẳn nhau -> không gộp
    evidence_claim_ids = {e.claim_id for e in state.evidence}
    claim_ids = {c.id for c in state.claims}
    assert evidence_claim_ids == claim_ids  # mọi bằng chứng trỏ về claim có thật

    # Bước 5 — EEC/IR tính được cho từng claim có bằng chứng
    assert len(state.metrics) == 2
    for m in state.metrics:
        assert m.raw_source_count == 1
        assert m.independence_ratio == 1.0  # 1 nguồn/claim -> độc lập tuyệt đối

    # Bước 6 — báo cáo tham chiếu ĐÚNG claim_id thật (không phải id bịa)
    assert state.report is not None
    assert len(state.report.statements) == 2
    for statement in state.report.statements:
        assert statement.evidence_ids  # có gắn evidence thật
        assert statement.source_urls  # có gắn link nguồn thật
    assert state.report.summary_vi == "Tóm tắt tổng thể bằng tiếng Việt."

    # Liên kết nhận định -> nhánh kế hoạch phải sống sót qua cả 6 bước: bước 3
    # gán sub_query_id cho Claim, bước 6 chép sang câu trích dẫn. Đứt ở giữa
    # thì báo cáo mất bố cục và mục "chưa trả lời được" luôn rỗng một cách
    # im lặng.
    sub_query_ids = {sq.id for sq in state.plan.sub_queries}
    assert {st.sub_query_id for st in state.report.statements} <= sub_query_ids
    assert all(st.sub_query_id for st in state.report.statements)
    da_tra_loi = {st.sub_query_id for st in state.report.statements}
    assert {g.sub_query_id for g in state.report.unanswered_sub_queries} == (
        sub_query_ids - da_tra_loi
    )

    # Hồ sơ tin cậy phải có cho MỌI nguồn và khớp id nguồn thật — báo cáo lẫn
    # giao diện đều tra theo url/source_id, lệch một cái là chú thích hiện
    # nhầm nguồn mà không báo lỗi.
    assert len(state.source_profiles) == len(state.sources)
    assert {h.source_id for h in state.source_profiles} == {s.id for s in state.sources}
    assert {h.url for h in state.source_profiles} == {s.url for s in state.sources}


def test_pipeline_never_raises_workflow_limit_exceeded_to_caller():
    # StepBudget dùng kiểu dừng hợp tác — orchestrator.run() không bao giờ để
    # lộ WorkflowLimitExceeded ra ngoài, kể cả khi trần bước rất thấp.
    load_config.cache_clear()
    config = load_config()
    config.workflow_limits.max_steps = 1  # rất thấp: chỉ đủ 1 lệnh gọi API

    source_a = Source(url="https://a.vn", raw_text=f"{_QUOTE_A} thêm chữ.", language=SourceLanguage.VI)
    llm = FakeLLMClient(
        json_responses=[_planning_response, _report_response]  # không có JSON cho extraction
    )
    search_provider = FakeSearchProvider(default=[source_a])
    agent = _build_agent(llm, search_provider, config=config)

    try:
        state = agent.run("câu hỏi bất kỳ")
    except WorkflowLimitExceeded:
        raise AssertionError(
            "DeepResearchAgent.run() không được để lộ WorkflowLimitExceeded ra ngoài"
        )

    # Với max_steps=1: bước 2 dùng hết ngân sách ngay ở truy vấn đầu tiên.
    # Từ 17/10/2026 bước 3 có hạn mức đọc riêng (max_nguon_doc_moi_vong) nên
    # vẫn đọc nguồn đã thu; ở đây không có JSON bóc tách hợp lệ nên không ra
    # nhận định -> pipeline vẫn chạy hết 6 bước, báo cáo rỗng thay vì crash.
    assert state.report is not None
    assert state.claims == []
    assert state.evidence == []


def test_report_reflects_only_claims_with_grounded_evidence():
    # Trích dẫn bịa đặt (không có trong raw_text) bị lọc ở bước 3 -> không có
    # claim nào -> bước 6 trả báo cáo rỗng có thông báo, không tự bịa nội dung.
    load_config.cache_clear()
    source = Source(url="https://a.vn", raw_text="Nội dung không liên quan.")
    llm = FakeLLMClient(
        json_responses=[
            _planning_response,
            lambda messages, system: {
                "items": [{"sub_query_id": None, "claim": "Bịa đặt", "quote": "câu không có thật"}]
            },
        ]
    )
    search_provider = FakeSearchProvider(default=[source])
    agent = _build_agent(llm, search_provider)

    state = agent.run("câu hỏi bất kỳ")

    assert state.claims == []
    assert state.report is not None
    assert state.report.statements == []
    assert "Không tìm thấy bằng chứng" in state.report.summary_vi


def test_so_do_tien_do_tach_rieng_so_nguon_hoc_thuat(monkeypatch) -> None:
    """Đầu nối học thuật trả list rỗng khi OpenAlex lỗi mạng (đúng hợp đồng
    interface, không raise). Không có số đo riêng thì đọc log một lần chạy
    không phân biệt được "chủ đề không có paper" với "đầu nối chết"."""
    _mock_segment(monkeypatch)
    load_config.cache_clear()
    paper = Source(
        url="https://doi.org/10.1/x",
        raw_text=f"Nghiên cứu ghi nhận {_QUOTE_A} trong giai đoạn khảo sát.",
        language=SourceLanguage.VI,
        source_type=SourceType.SCHOLARLY,
        retrieved_via="connector:openalex",
    )
    llm = FakeLLMClient(
        json_responses=[
            _planning_response,
            _extraction_response_factory(_QUOTE_A, "Thuế carbon làm giảm xuất khẩu thép."),
            _extraction_response_factory(_QUOTE_A, "Thuế carbon làm giảm xuất khẩu thép."),
            _report_response,
        ]
    )
    su_kien: list = []
    agent = _build_agent(
        llm,
        FakeSearchProvider(default=[Source(url="https://a.vn", raw_text="Tin trong nước.")]),
        on_step=su_kien.append,
        scholarly_provider=FakeSearchProvider(default=[paper]),
    )

    agent.run("Tác động của thuế carbon EU tới xuất khẩu thép Việt Nam?")

    buoc2 = [e for e in su_kien if e.step == 2 and e.state == "done"]
    assert len(buoc2) == 1
    assert buoc2[0].stats["so_nguon_hoc_thuat"] == 1
    assert buoc2[0].stats["so_nguon"] == 2


# --- Kênh tiến độ (pipeline/progress.py) ------------------------------------
#
# Vì sao test kỹ phần này: nó là thứ duy nhất phía UI dựa vào để biết một lần
# chạy đang ở đâu. Sai thứ tự hay thiếu sự kiện `failed` thì giao diện vẫn
# "chạy được" nhưng báo sai chỗ đang tắc — loại lỗi không ai thấy khi demo
# bằng dữ liệu giả lập nhanh, chỉ lộ ra khi chạy thật mất vài phút.


def _mock_segment(monkeypatch):
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    load_config.cache_clear()


def test_on_step_phat_started_va_done_cho_ca_6_buoc(monkeypatch):
    _mock_segment(monkeypatch)
    events = []

    _agent_chay_duoc(on_step=events.append).run("Câu hỏi nghiên cứu")

    assert [(e.step, e.state) for e in events] == [
        (buoc, trang_thai)
        for buoc in range(1, 7)
        for trang_thai in ("started", "done")
    ]
    assert [e.code for e in events if e.state == "done"] == [
        "planning", "search", "extraction", "merging", "evaluation", "report"
    ]
    # `started` chưa có gì để đếm; `done` thì phải có số đo, nếu không UI chỉ
    # hiện được dấu tích mà không nói được bước đó thu về bao nhiêu.
    assert all(e.stats == {} for e in events if e.state == "started")
    assert all(e.stats for e in events if e.state == "done")
    assert all(e.error is None for e in events)


def test_su_kien_done_mang_so_do_de_chan_doan_bao_cao_rong(monkeypatch):
    """Nguồn không có toàn văn bị bộ lọc grounding loại sạch ở bước 3, khiến
    báo cáo ra rỗng một cách hợp lệ. Số đo của bước 2 phải nói được điều đó."""
    _mock_segment(monkeypatch)
    events = []
    nguon_rong = Source(url="https://paywall.vn", raw_text="", language=SourceLanguage.VI)
    nguon_day = Source(
        url="https://a.vn",
        raw_text=f"Báo cáo cho biết {_QUOTE_A} trong năm nay.",
        language=SourceLanguage.VI,
    )

    _agent_chay_duoc(
        on_step=events.append,
        search_provider=FakeSearchProvider(default=[nguon_rong, nguon_day]),
    ).run("Câu hỏi nghiên cứu")

    buoc2 = next(e for e in events if e.code == "search" and e.state == "done")
    assert buoc2.stats["so_nguon"] == 2
    assert buoc2.stats["so_nguon_thieu_toan_van"] == 1


def test_buoc_vo_phat_failed_dung_buoc_do_va_khong_phat_done(monkeypatch):
    _mock_segment(monkeypatch)
    events = []

    class _SearchLoi(FakeSearchProvider):
        def search(self, *args, **kwargs):
            raise RuntimeError("mạng lỗi")

    agent = _agent_chay_duoc(on_step=events.append, search_provider=_SearchLoi(default=[]))
    with pytest.raises(RuntimeError):
        agent.run("Câu hỏi nghiên cứu")

    assert [(e.step, e.state) for e in events] == [
        (1, "started"), (1, "done"), (2, "started"), (2, "failed")
    ]
    assert "RuntimeError" in events[-1].error
    assert "mạng lỗi" in events[-1].error


def test_callback_nem_loi_khong_lam_vo_pipeline(monkeypatch):
    """Một lần chạy thật tốn token và vài phút; client SSE ngắt kết nối giữa
    đường không được phép làm mất kết quả đó."""
    _mock_segment(monkeypatch)

    def _callback_loi(_event):
        raise BrokenPipeError("client đã ngắt kết nối")

    state = _agent_chay_duoc(on_step=_callback_loi).run("Câu hỏi nghiên cứu")

    assert state.report is not None
    assert state.steps_taken == 6


def test_khong_truyen_on_step_thi_pipeline_chay_nhu_cu(monkeypatch):
    _mock_segment(monkeypatch)
    state = _agent_chay_duoc().run("Câu hỏi nghiên cứu")
    assert state.report is not None


def test_che_do_theo_muc_chay_duoc_end_to_end(monkeypatch):
    """Chế độ per_section: mỗi nhánh một lượt gọi, và kết quả kiểm cơ học
    được lưu lại trên state chứ không chỉ in ra log."""
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    load_config.cache_clear()
    config = load_config()
    config.report.synthesis_mode = "per_section"
    config.conflict_detection.enabled = False

    claim_text_a = "Thuế carbon làm giảm ~10% xuất khẩu thép sang EU."
    source_a = Source(
        url="https://a.vn",
        raw_text=f"Theo phân tích, {_QUOTE_A} Đây là ước tính sơ bộ.",
        language=SourceLanguage.VI,
    )
    llm = FakeLLMClient(
        json_responses=[
            _planning_response,
            _extraction_response_factory(_QUOTE_A, claim_text_a),
            # một lượt cho nhánh có bằng chứng + một lượt tóm tắt
            {"cau": [{"text_vi": claim_text_a, "text_en": "Carbon tax cuts steel exports to the EU by ~10%.", "evidence_ids": ["KHONG_BIET"]}]},
            {"summary_vi": "Tác động tập trung ở xuất khẩu.", "summary_en": "Impact concentrated in exports."},
        ]
    )
    agent = _build_agent(llm, FakeSearchProvider(default=[source_a]), config=config)
    state = agent.run("Tác động của chính sách thuế carbon đến ngành thép Việt Nam")

    # Model trả id bịa -> câu bị loại ngay tại lớp soạn, không lọt vào báo cáo.
    assert state.report is not None
    assert state.report.statements == []
    assert state.bao_cao_kiem_tra is not None
    assert state.bao_cao_kiem_tra.so_cau == 0
    # Nhánh không có câu nào phải hiện thành khoảng trống, không biến mất.
    assert len(state.report.unanswered_sub_queries) == len(state.plan.sub_queries)



def test_loi_phat_hien_bat_dong_khong_lam_vo_lan_chay(monkeypatch):
    """07/11/2026: Gemini 429 ở lượt phát hiện bất đồng làm hỏng cả lần chạy
    sau khi đã trả tiền cho bước 1–5. Nay bước phụ này lỗi thì báo cáo vẫn
    được viết, kèm cờ 'chưa kiểm' (khác với 'không có bất đồng')."""
    def _no(*a, **k):
        raise RuntimeError("429 RESOURCE_EXHAUSTED")

    monkeypatch.setattr("vi_research_agent.pipeline.orchestrator.phat_hien_bat_dong", _no)
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words", lambda text, segmenter: text.split()
    )
    agent = _agent_chay_duoc()
    agent.config.conflict_detection.enabled = True
    state = agent.run("Câu hỏi")
    assert state.report is not None
    assert state.report.loi_kiem_bat_dong and "RESOURCE_EXHAUSTED" in state.report.loi_kiem_bat_dong
    assert state.conflicts == []
    # Báo cáo giả lập ở đây rỗng (đường "không có nhận định" bỏ qua mục bất
    # đồng — đúng), nên kiểm thẳng khối bất đồng.
    from vi_research_agent.export.markdown import _khoi_bat_dong

    assert "Chưa kiểm được bất đồng" in "\n".join(_khoi_bat_dong(state.report, {}, {}))
    state.report.loi_kiem_bat_dong = None
    assert _khoi_bat_dong(state.report, {}, {}) == [], "đã kiểm, không có bất đồng → không in gì"



def test_bat_dong_het_han_muc_gan_co_het_han_muc(monkeypatch):
    """Lỗi hết hạn mức ở bước phụ: lần chạy vẫn ra báo cáo, nhưng state mang
    cờ het_han_muc để chạy hàng loạt dừng cả đợt."""
    def _het(*a, **k):
        raise RuntimeError("429 You exceeded your current quota … RESOURCE_EXHAUSTED")

    monkeypatch.setattr("vi_research_agent.pipeline.orchestrator.phat_hien_bat_dong", _het)
    monkeypatch.setattr("vi_research_agent.pipeline.step3_extraction.segment_words", lambda text, segmenter: text.split())
    agent = _agent_chay_duoc()
    agent.config.conflict_detection.enabled = True
    state = agent.run("Câu hỏi")
    assert state.report is not None and state.report.loi_kiem_bat_dong
    assert state.het_han_muc and "scoring_llm" in state.het_han_muc


def test_bat_dong_loi_thuong_khong_gan_co_het_han_muc(monkeypatch):
    def _loi(*a, **k):
        raise ValueError("JSON hỏng")

    monkeypatch.setattr("vi_research_agent.pipeline.orchestrator.phat_hien_bat_dong", _loi)
    monkeypatch.setattr("vi_research_agent.pipeline.step3_extraction.segment_words", lambda text, segmenter: text.split())
    agent = _agent_chay_duoc()
    agent.config.conflict_detection.enabled = True
    state = agent.run("Câu hỏi")
    assert state.report.loi_kiem_bat_dong and state.het_han_muc is None
