import pytest
from fakes import FakeEmbeddingModel, FakeLLMClient

from vi_research_agent.models.schemas import ResearchPlan, Source, SourceLanguage, SubQuery
from vi_research_agent.pipeline.step3_extraction import extract_evidence
from vi_research_agent.pipeline.step_budget import StepBudget

_QUOTE_A = "Lạm phát tăng 5% trong quý 2."
_QUOTE_B = "CPI quý 2 tăng 5% so với cùng kỳ năm trước."
_CLAIM_TEXT_A = "Lạm phát tăng 5% trong quý 2 năm nay."
_CLAIM_TEXT_B = "CPI quý 2 tăng 5%."


@pytest.fixture(autouse=True)
def _tach_tu_gia_lap(monkeypatch):
    """Từ 07/11/2026 tách từ theo ngôn ngữ của ĐOẠN TRÍCH (không phải nhãn
    nguồn), nên mọi trích dẫn tiếng Việt trong file này đều được tách từ —
    giả lập để test không phụ thuộc underthesea."""
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )


def _plan_with_one_sub_query() -> tuple[ResearchPlan, SubQuery]:
    sq = SubQuery(text="lạm phát quý 2 là bao nhiêu")
    plan = ResearchPlan(original_query="q", sub_queries=[sq])
    return plan, sq


def test_extracts_evidence_grounded_in_source_text(monkeypatch):
    # underthesea không nhất thiết cài trong môi trường chạy test thuần
    # thuật toán — giả lập segment_words để test này không phụ thuộc nó,
    # chỉ cần xác nhận step3 CÓ gọi tách từ cho nguồn tiếng Việt.
    monkeypatch.setattr(
        "vi_research_agent.pipeline.step3_extraction.segment_words",
        lambda text, segmenter: text.split(),
    )
    plan, sq = _plan_with_one_sub_query()
    source = Source(
        url="https://a.vn",
        raw_text=f"Theo báo cáo mới nhất, {_QUOTE_A} Đây là mức tăng cao nhất năm.",
        language=SourceLanguage.VI,
    )
    llm = FakeLLMClient(
        json_responses=[
            {"items": [{"sub_query_id": sq.id, "claim": _CLAIM_TEXT_A, "quote": _QUOTE_A}]}
        ]
    )
    embedding_model = FakeEmbeddingModel()

    claims, evidence, _thong_ke = extract_evidence(plan, [source], llm, embedding_model)

    assert len(claims) == 1
    assert len(evidence) == 1
    assert evidence[0].quote == _QUOTE_A
    assert evidence[0].claim_id == claims[0].id
    assert evidence[0].embedding is not None
    assert evidence[0].segmented_tokens  # tiếng Việt -> có tách từ


def test_fabricated_quote_not_present_in_source_is_dropped():
    plan, sq = _plan_with_one_sub_query()
    source = Source(url="https://a.vn", raw_text="Nội dung không liên quan gì cả.")
    llm = FakeLLMClient(
        json_responses=[
            {
                "items": [
                    {
                        "sub_query_id": sq.id,
                        "claim": "Nhận định bịa đặt",
                        "quote": "Câu này không hề có trong tài liệu gốc",
                    }
                ]
            }
        ]
    )
    claims, evidence, _thong_ke = extract_evidence(plan, [source], llm, FakeEmbeddingModel())
    assert claims == []
    assert evidence == []


def test_llm_json_error_on_one_source_does_not_abort_others():
    plan, sq = _plan_with_one_sub_query()
    broken_source = Source(url="https://broken.vn", raw_text=f"{_QUOTE_A} và thêm chữ.")
    ok_source = Source(url="https://ok.vn", raw_text=f"{_QUOTE_B} và thêm chữ.")
    llm = FakeLLMClient(
        json_responses=[
            ValueError("invalid json from model"),
            {"items": [{"sub_query_id": sq.id, "claim": _CLAIM_TEXT_B, "quote": _QUOTE_B}]},
        ]
    )
    claims, evidence, _thong_ke = extract_evidence(
        plan, [broken_source, ok_source], llm, FakeEmbeddingModel()
    )
    assert len(evidence) == 1
    assert evidence[0].quote == _QUOTE_B


def test_claims_with_similar_embeddings_are_merged_despite_different_wording():
    plan, sq = _plan_with_one_sub_query()
    source_a = Source(url="https://a.vn", raw_text=f"{_QUOTE_A} chi tiết thêm.")
    source_b = Source(url="https://b.vn", raw_text=f"{_QUOTE_B} chi tiết thêm.")
    llm = FakeLLMClient(
        json_responses=[
            {"items": [{"sub_query_id": sq.id, "claim": _CLAIM_TEXT_A, "quote": _QUOTE_A}]},
            {"items": [{"sub_query_id": sq.id, "claim": _CLAIM_TEXT_B, "quote": _QUOTE_B}]},
        ]
    )
    # Hai claim_text khác câu chữ nhưng được gán VECTOR GIỐNG NHAU để mô
    # phỏng "embedding coi là cùng một ý" — đây là hành vi MỚI cần kiểm chứng.
    embedding_model = FakeEmbeddingModel(
        vector_for_text={_CLAIM_TEXT_A: [1.0, 0.0], _CLAIM_TEXT_B: [1.0, 0.0]}
    )

    claims, evidence, _thong_ke = extract_evidence(
        plan, [source_a, source_b], llm, embedding_model, claim_similarity_threshold=0.85
    )

    assert len(claims) == 1  # gộp thành 1 Claim dù câu chữ khác nhau
    assert len(evidence) == 2
    assert {e.claim_id for e in evidence} == {claims[0].id}
    assert set(claims[0].evidence_ids) == {e.id for e in evidence}


def test_claims_with_dissimilar_embeddings_stay_separate():
    plan, sq = _plan_with_one_sub_query()
    source_a = Source(url="https://a.vn", raw_text=f"{_QUOTE_A} chi tiết thêm.")
    source_b = Source(url="https://b.vn", raw_text=f"{_QUOTE_B} chi tiết thêm.")
    llm = FakeLLMClient(
        json_responses=[
            {"items": [{"sub_query_id": sq.id, "claim": _CLAIM_TEXT_A, "quote": _QUOTE_A}]},
            {"items": [{"sub_query_id": sq.id, "claim": _CLAIM_TEXT_B, "quote": _QUOTE_B}]},
        ]
    )
    embedding_model = FakeEmbeddingModel(
        vector_for_text={_CLAIM_TEXT_A: [1.0, 0.0], _CLAIM_TEXT_B: [0.0, 1.0]}  # trực giao
    )

    claims, evidence, _thong_ke = extract_evidence(
        plan, [source_a, source_b], llm, embedding_model, claim_similarity_threshold=0.85
    )

    assert len(claims) == 2
    assert {e.claim_id for e in evidence} == {c.id for c in claims}


def test_invalid_sub_query_id_is_dropped_to_none():
    plan, _sq = _plan_with_one_sub_query()
    source = Source(url="https://a.vn", raw_text=f"{_QUOTE_A} thêm.")
    llm = FakeLLMClient(
        json_responses=[
            {
                "items": [
                    {"sub_query_id": "khong-ton-tai", "claim": _CLAIM_TEXT_A, "quote": _QUOTE_A}
                ]
            }
        ]
    )
    claims, _evidence, _thong_ke = extract_evidence(plan, [source], llm, FakeEmbeddingModel())
    assert claims[0].sub_query_id is None


def test_sources_with_empty_raw_text_are_skipped_without_calling_llm():
    plan, _sq = _plan_with_one_sub_query()
    empty_source = Source(url="https://empty.vn", raw_text="   ")
    llm = FakeLLMClient(json_responses=[{"items": []}])
    claims, evidence, _thong_ke = extract_evidence(plan, [empty_source], llm, FakeEmbeddingModel())
    assert claims == []
    assert evidence == []
    assert llm.calls == []  # không lãng phí lệnh gọi LLM cho nguồn rỗng


def test_step_budget_stops_processing_remaining_sources():
    plan, sq = _plan_with_one_sub_query()
    sources = [
        Source(url=f"https://s{i}.vn", raw_text=f"{_QUOTE_A} thêm chữ {i}.") for i in range(5)
    ]
    llm = FakeLLMClient(
        json_responses=[
            {"items": [{"sub_query_id": sq.id, "claim": _CLAIM_TEXT_A, "quote": _QUOTE_A}]}
            for _ in range(5)
        ]
    )
    budget = StepBudget(max_steps=2)
    extract_evidence(plan, sources, llm, FakeEmbeddingModel(), step_budget=budget)
    assert len(llm.calls) == 2  # dừng sau 2 nguồn, không xử lý hết 5
    assert budget.used == 2


def test_ngon_ngu_lay_theo_doan_trich_khong_theo_trang():
    """Trang gán 'other' (tiếng Anh không có chữ Việt) và trang tiếng Việt
    trích một câu tiếng Anh: ngôn ngữ dùng ở bước 4 là của đoạn trích."""
    plan, sq = _plan_with_one_sub_query()
    q_en = "Vietnam's steel exports to the EU fell by 8% in the first quarter."
    trang_en = Source(url="https://en.x", raw_text=f"Report. {q_en}", language=SourceLanguage.OTHER)
    trang_vi = Source(url="https://vi.x", raw_text=f"Theo Reuters: {q_en} Đây là số mới.", language=SourceLanguage.VI)
    llm = FakeLLMClient(json_responses=[
        {"items": [{"sub_query_id": sq.id, "claim": "Xuất khẩu thép giảm 8%", "quote": q_en}]},
        {"items": [{"sub_query_id": sq.id, "claim": "Xuất khẩu thép giảm 8%", "quote": q_en}]},
    ])
    _c, ev, _ = extract_evidence(plan, [trang_en, trang_vi], llm, FakeEmbeddingModel())
    assert [e.language for e in ev] == [SourceLanguage.EN, SourceLanguage.EN]
    assert all(e.segmented_tokens == [] for e in ev), "câu tiếng Anh không tách từ tiếng Việt"
