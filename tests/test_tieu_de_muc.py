"""Tiêu đề mục tiếng Việt (L7, 11/11/2026)."""
from fakes import FakeLLMClient

from vi_research_agent.models.schemas import BilingualReport, CitedStatement, ResearchPlan, SubQueryGap, SubQuery
from vi_research_agent.report.sections import dat_tieu_de_muc

PLAN = ResearchPlan(original_query="Thuế TNCN 2026 thay đổi gì?", sub_queries=[
    SubQuery(id="a", text="Vietnam personal income tax law 2025 amendment brackets", priority=1),
    SubQuery(id="b", text="giảm trừ gia cảnh 2026", priority=2),
    SubQuery(id="c", text="thuế suất", priority=3),
])


def test_dien_dat_lai_va_loc_so_la():
    llm = FakeLLMClient(json_responses=[{"tieu_de": [
        {"id": "a", "tieu_de": "Sửa đổi Luật Thuế TNCN 2025 và các bậc thuế."},
        {"id": "b", "tieu_de": "Giảm trừ gia cảnh 15,5 triệu từ 2026"},   # thêm số → bỏ
        {"id": "x", "tieu_de": "id lạ"},
    ]}])
    td = dat_tieu_de_muc(PLAN, llm)
    assert td == {"a": "Sửa đổi Luật Thuế TNCN 2025 và các bậc thuế"}
    noi_dung = llm.calls[0]["messages"][0].content
    assert "id=a" in noi_dung and "Thuế TNCN 2026" in noi_dung


def test_loi_thi_rong():
    def _hong(_m, _s):
        raise ValueError("JSON hỏng")

    assert dat_tieu_de_muc(PLAN, FakeLLMClient(json_responses=[_hong])) == {}


def test_markdown_dung_tieu_de_moi_va_quay_ve_nguyen_van():
    from vi_research_agent.export.markdown import _khoi_khoang_trong, _nhom_theo_nhanh

    r = BilingualReport(query="q", statements=[
        CitedStatement(text_vi="x", text_en="", evidence_ids=["e"], sub_query_id="a"),
        CitedStatement(text_vi="y", text_en="", evidence_ids=["e"], sub_query_id="b"),
    ], unanswered_sub_queries=[SubQueryGap(sub_query_id="c", text="thuế suất")],
       tieu_de_muc={"a": "Sửa đổi Luật Thuế TNCN", "c": "Thuế suất mới"})
    assert [t for t, _ in _nhom_theo_nhanh(r, PLAN)] == ["Sửa đổi Luật Thuế TNCN", "giảm trừ gia cảnh 2026"]
    assert "- Thuế suất mới" in "\n".join(_khoi_khoang_trong(r))
