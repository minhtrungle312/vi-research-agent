"""Test cho các chỗ pipeline LOẠI BỎ dữ liệu.

Ba bước 1/3/6 đều có nhánh "bỏ qua rồi đi tiếp" — đúng về mặt chịu lỗi, nhưng
nếu im lặng thì ở Chương 4 chúng hiện ra dưới dạng con số thấp không giải thích
được: nguồn bị mất vì JSON hỏng trông y hệt nguồn không liên quan, Claim bị LLM
bỏ sót trông y hệt Claim không có bằng chứng. Các test dưới đây pin việc mất mát
được ĐẾM và báo ra, chứ không pin "không có mất mát".

Phát hiện từ lần chạy thử prompt 19/09/2026 (xem BAO_CAO_CHAY_THU_PROMPT.md).
"""
from __future__ import annotations

import logging

import pytest

from fakes import FakeLLMClient
from vi_research_agent.models.schemas import (
    Claim,
    EvidenceMetrics,
    ExtractedEvidence,
    ResearchPlan,
    Source,
    SourceLanguage,
    SourceType,
    SubQuery,
)
from vi_research_agent.pipeline.step1_planning import plan_research
from vi_research_agent.pipeline.step3_extraction import _collect_raw_items, _sub_queries_block
from vi_research_agent.pipeline.step6_report_synthesis import synthesize_report
from vi_research_agent.terminology.glossary import Glossary

from datetime import datetime, timezone


def _nguon(text: str, sid: str = "s1") -> Source:
    return Source(
        id=sid,
        url=f"https://vidu.vn/{sid}",
        title="tieu de",
        raw_text=text,
        language=SourceLanguage.VI,
        retrieved_at=datetime.now(timezone.utc),
        retrieved_via="test",
        source_type=SourceType.WEB,
    )


def test_buoc1_bo_truy_van_con_sai_luoc_do_thay_vi_sap(caplog):
    """Một phần tử sai lược đồ chỉ mất phần tử đó, và phải để lại cảnh báo."""
    llm = FakeLLMClient(json_responses=[{
        "sub_queries": [
            {"text": "truy vấn hợp lệ", "rationale": "r", "priority": 1},
            {"rationale": "thiếu text nên hỏng"},
            {"text": "truy vấn hợp lệ 2"},
        ],
        "information_needs": ["a"],
        "domain_hint": "pháp luật",
    }])
    with caplog.at_level(logging.WARNING):
        plan = plan_research("câu hỏi", llm)

    assert len(plan.sub_queries) == 2
    assert any("1/3" in m for m in caplog.messages)


def test_buoc1_khong_con_truy_van_nao_thi_dung_som():
    """Kế hoạch rỗng phải dừng tại bước 1, không để bước 2 chạy tốn tiền."""
    llm = FakeLLMClient(json_responses=[{"sub_queries": [{"rationale": "hỏng"}]}])
    with pytest.raises(ValueError, match="truy vấn con hợp lệ"):
        plan_research("câu hỏi", llm)


def test_buoc3_dem_trich_dan_bia_va_id_sai(caplog):
    """Trích dẫn không có trong tài liệu và sub_query_id lạ đều phải đếm được."""
    plan = ResearchPlan(
        original_query="chính sách tuyển sinh",
        sub_queries=[SubQuery(id="sq1", text="tuyển sinh")],
    )
    src = _nguon("Trường công bố thời gian nhận hồ sơ đăng ký dự thi.")
    llm = FakeLLMClient(json_responses=[{
        "items": [
            {"sub_query_id": "sq1", "claim": "c1", "quote": "nhận hồ sơ đăng ký dự thi"},
            {"sub_query_id": "sq1", "claim": "c2", "quote": "câu này không có trong tài liệu"},
            {"sub_query_id": "sq-khong-ton-tai", "claim": "c3", "quote": "Trường công bố"},
            {"sub_query_id": None, "claim": "", "quote": "Trường công bố"},
        ]
    }])
    with caplog.at_level(logging.WARNING):
        items, _thong_ke = _collect_raw_items(plan, [src], llm)

    assert [i.claim_text for i in items] == ["c1", "c3"]
    assert [i.sub_query_id for i in items] == ["sq1", None]  # id lạ bị hạ xuống None
    msg = "\n".join(caplog.messages)
    assert "1 trích dẫn không nguyên văn" in msg
    assert "1 sub_query_id không hợp lệ" in msg
    assert "1 mục thiếu claim/quote" in msg


def test_buoc3_prompt_mang_theo_cau_hoi_goc():
    """Câu hỏi gốc phải có trong ngữ cảnh: thiếu nó, model coi truy vấn con là
    điều kiện khớp từ khoá và bỏ qua tài liệu đúng chủ đề (đo được 1/10 so với
    3/10 tài liệu trong lần chạy thử 19/09/2026)."""
    plan = ResearchPlan(
        original_query="Thủ tục đăng ký dự thi thay đổi thế nào?",
        sub_queries=[SubQuery(id="sq1", text="quy chế tuyển sinh 2025")],
    )
    block = _sub_queries_block(plan)
    assert "Thủ tục đăng ký dự thi thay đổi thế nào?" in block
    assert "không phải điều kiện khớp từ khoá" in block


def test_buoc6_bao_claim_bi_bo_sot(caplog):
    """Claim có bằng chứng nhưng vắng mặt trong báo cáo phải được đếm."""
    plan = ResearchPlan(original_query="q", sub_queries=[SubQuery(id="sq1", text="t")])
    c1 = Claim(id="c1", text="nhận định 1", evidence_ids=["e1"])
    c2 = Claim(id="c2", text="nhận định 2", evidence_ids=["e2"])
    src = _nguon("văn bản nguồn")
    evs = [
        ExtractedEvidence(id="e1", source_id="s1", claim_id="c1", quote="văn bản"),
        ExtractedEvidence(id="e2", source_id="s1", claim_id="c2", quote="nguồn"),
    ]
    mets = [
        EvidenceMetrics(claim_id=c.id, raw_source_count=1,
                        effective_evidence_count=1.0, independence_ratio=1.0)
        for c in (c1, c2)
    ]
    llm = FakeLLMClient(json_responses=[{
        "statements": [
            {"claim_id": "c1", "text_vi": "câu tiếng Việt", "text_en": "english"},
            {"claim_id": "c-la", "text_vi": "x", "text_en": "y"},
        ],
        "summary_vi": "tóm tắt",
        "summary_en": "summary",
    }])
    with caplog.at_level(logging.WARNING):
        rep = synthesize_report(plan, [c1, c2], evs, mets, [src], llm, Glossary())

    assert [st.claim_id for st in rep.statements] == ["c1"]
    msg = "\n".join(caplog.messages)
    assert "1/2 Claim không xuất hiện" in msg
    assert "1 claim_id lạ" in msg


def test_buoc6_bao_cau_thieu_mot_ve_ngon_ngu(caplog):
    """Báo cáo song ngữ thiếu một vế vẫn được giữ lại nhưng phải báo ra."""
    plan = ResearchPlan(original_query="q", sub_queries=[SubQuery(id="sq1", text="t")])
    c1 = Claim(id="c1", text="nhận định", evidence_ids=["e1"])
    src = _nguon("văn bản nguồn")
    evs = [ExtractedEvidence(id="e1", source_id="s1", claim_id="c1", quote="văn bản")]
    mets = [EvidenceMetrics(claim_id="c1", raw_source_count=1,
                            effective_evidence_count=1.0, independence_ratio=1.0)]
    llm = FakeLLMClient(json_responses=[{
        "statements": [{"claim_id": "c1", "text_vi": "chỉ có tiếng Việt", "text_en": "  "}],
        "summary_vi": "tóm tắt",
        "summary_en": "summary",
    }])
    with caplog.at_level(logging.WARNING):
        synthesize_report(plan, [c1], evs, mets, [src], llm, Glossary())

    assert "1 câu thiếu một vế ngôn ngữ" in "\n".join(caplog.messages)
