"""Test bước 6 — bố cục báo cáo theo nhánh kế hoạch, khoảng trống, bất đồng.

Trước đây bước 6 nhận ``plan`` chỉ để lấy ``original_query``: cấu trúc kế
hoạch bị vứt đúng ở bước cuối, nên báo cáo là một danh sách phẳng không nói
được nhánh nào đã trả lời và nhánh nào tìm mà không ra gì.
"""
from __future__ import annotations

from fakes import FakeLLMClient

from vi_research_agent.models.schemas import (
    Claim,
    EvidenceConflict,
    ExtractedEvidence,
    ResearchPlan,
    Source,
    SubQuery,
)
from vi_research_agent.pipeline.step6_report_synthesis import synthesize_report
from vi_research_agent.terminology.glossary import Glossary

_SQ1 = SubQuery(id="sq1", text="chính sách thuế carbon của EU", priority=2)
_SQ2 = SubQuery(id="sq2", text="tác động tới ngành thép", priority=1)
_SQ3 = SubQuery(id="sq3", text="phản ứng của doanh nghiệp", priority=3)


def _bo_du_lieu():
    plan = ResearchPlan(original_query="CBAM ảnh hưởng gì?", sub_queries=[_SQ1, _SQ2, _SQ3])
    c1 = Claim(id="c1", text="EU áp CBAM từ 2026", sub_query_id="sq1")
    c2 = Claim(id="c2", text="Thép chịu thêm chi phí", sub_query_id="sq2")
    s1, s2 = Source(id="s1", url="https://a.vn"), Source(id="s2", url="https://b.vn")
    ev = [
        ExtractedEvidence(id="e1", source_id="s1", claim_id="c1", quote="CBAM có hiệu lực 2026."),
        ExtractedEvidence(id="e2", source_id="s2", claim_id="c2", quote="Chi phí tăng 200 triệu USD."),
    ]
    for c, e in ((c1, "e1"), (c2, "e2")):
        c.evidence_ids = [e]
    return plan, [c1, c2], ev, [s1, s2]


def _tra_loi_day_du(messages, _system):
    import re

    ids = re.findall(r"\[claim_id=([\w-]+)\]", messages[0].content)
    return {
        "statements": [
            {"claim_id": cid, "text_vi": f"Câu {cid}.", "text_en": f"Statement {cid}."}
            for cid in ids
        ],
        "summary_vi": "Tóm tắt.",
        "summary_en": "Summary.",
    }


def test_ngu_canh_nhom_theo_truy_van_con_theo_thu_tu_uu_tien():
    plan, claims, ev, sources = _bo_du_lieu()
    llm = FakeLLMClient([_tra_loi_day_du])
    synthesize_report(plan, claims, ev, [], sources, llm, Glossary())

    prompt = llm.calls[0]["messages"][0].content
    assert "### Truy vấn con: tác động tới ngành thép" in prompt
    assert "### Truy vấn con: chính sách thuế carbon của EU" in prompt
    # sq2 có priority=1 nên phải đứng trước sq1 — bố cục báo cáo khớp thứ tự
    # ưu tiên đã lập kế hoạch, không phải thứ tự ngẫu nhiên của dict.
    assert prompt.index("tác động tới ngành thép") < prompt.index("chính sách thuế carbon")
    # Nhánh không có bằng chứng thì không chiếm chỗ trong ngữ cảnh
    assert "phản ứng của doanh nghiệp" not in prompt


def test_sub_query_id_gan_tu_claim_khong_lay_tu_llm():
    """Cùng nguyên tắc với ``claim_id``: LLM không được tự khai liên kết."""
    plan, claims, ev, sources = _bo_du_lieu()

    def _tra_loi_gan_bay(messages, _system):
        payload = _tra_loi_day_du(messages, _system)
        for st in payload["statements"]:
            st["sub_query_id"] = "sq-gia-mao"
        return payload

    report = synthesize_report(
        plan, claims, ev, [], sources, FakeLLMClient([_tra_loi_gan_bay]), Glossary()
    )
    assert {st.sub_query_id for st in report.statements} == {"sq1", "sq2"}


def test_nhanh_khong_co_nhan_dinh_vao_muc_chua_tra_loi_duoc():
    plan, claims, ev, sources = _bo_du_lieu()
    report = synthesize_report(
        plan, claims, ev, [], sources, FakeLLMClient([_tra_loi_day_du]), Glossary()
    )
    assert [g.sub_query_id for g in report.unanswered_sub_queries] == ["sq3"]
    assert report.unanswered_sub_queries[0].text == "phản ứng của doanh nghiệp"


def test_claim_bi_llm_bo_sot_van_tinh_la_chua_tra_loi_duoc():
    """Tính trên câu thực sự in ra, không trên Claim thu được.

    Nhánh có Claim nhưng bị bước 6 bỏ sót thì với người đọc vẫn là nhánh
    không có câu trả lời — im lặng ở đây che đúng cái lỗi đó (chạm trần
    max_tokens là nguyên nhân hay gặp).
    """
    plan, claims, ev, sources = _bo_du_lieu()

    def _bo_sot_c2(messages, _system):
        payload = _tra_loi_day_du(messages, _system)
        payload["statements"] = [s for s in payload["statements"] if s["claim_id"] != "c2"]
        return payload

    report = synthesize_report(
        plan, claims, ev, [], sources, FakeLLMClient([_bo_sot_c2]), Glossary()
    )
    assert {g.sub_query_id for g in report.unanswered_sub_queries} == {"sq2", "sq3"}


def test_bat_dong_vao_ca_ngu_canh_viet_bai_lan_bao_cao():
    """Không đưa vào ngữ cảnh thì văn xuôi khẳng định một phía trong khi mục
    cuối nói các nguồn chưa thống nhất — hai nửa tài liệu nói ngược nhau."""
    plan, claims, ev, sources = _bo_du_lieu()
    xd = EvidenceConflict(
        evidence_id_a="e1",
        evidence_id_b="e2",
        source_url_a="https://a.vn",
        source_url_b="https://b.vn",
        loai="so_lieu",
        mo_ta="200 triệu USD so với 95 triệu USD",
    )
    llm = FakeLLMClient([_tra_loi_day_du])
    report = synthesize_report(
        plan, claims, ev, [], sources, llm, Glossary(), conflicts=[xd]
    )
    system = llm.calls[0]["system"]
    assert "BẤT ĐỒNG GIỮA CÁC NGUỒN" in system
    assert "200 triệu USD so với 95 triệu USD" in system
    assert report.conflicts == [xd]


def test_khong_co_bang_chung_van_liet_ke_khoang_trong_va_khong_goi_llm():
    plan, claims, _, sources = _bo_du_lieu()
    for c in claims:
        c.evidence_ids = []
    llm = FakeLLMClient([_tra_loi_day_du])
    report = synthesize_report(plan, claims, [], [], sources, llm, Glossary())
    assert llm.calls == []
    assert [g.sub_query_id for g in report.unanswered_sub_queries] == ["sq2", "sq1", "sq3"]
