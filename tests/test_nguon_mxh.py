"""Nguồn mạng xã hội không phải nguồn uy tín (10/11/2026, search/loai_nguon.py).

Đợt ghi50: facebook.com là domain được dẫn nhiều nhất, nguồn chỉ là đoạn trích
~145 ký tự, và 27% nhận định ≥ 2 nguồn dựa một phần vào mạng xã hội.
"""
import networkx as nx

import test_vong_nghien_cuu as _tv
import test_xep_nguon as _tx
from fakes import FakeLLMClient, FakeSearchProvider

from vi_research_agent.evidence.source_trust import lap_ho_so_nguon
from vi_research_agent.models.schemas import Claim, ExtractedEvidence, Source, SourceLanguage
from vi_research_agent.pipeline.step5_evidence_evaluation import evaluate_evidence
from vi_research_agent.search.loai_nguon import NHAN_MXH, la_mang_xa_hoi, tach_nguon_mxh


def test_nhan_dien_theo_ranh_gioi_nhan():
    assert la_mang_xa_hoi("https://www.facebook.com/baocongthuong/posts/1")
    assert la_mang_xa_hoi("https://m.facebook.com/x")
    assert la_mang_xa_hoi("https://youtu.be/abc") and la_mang_xa_hoi("https://vn.linkedin.com/posts/a")
    assert not la_mang_xa_hoi("https://notfacebook.com/a"), "hậu tố phải ở ranh giới nhãn"
    assert not la_mang_xa_hoi("https://vnexpress.net/a")
    assert la_mang_xa_hoi("https://example.org/a", ["example.org"]) and not la_mang_xa_hoi("https://facebook.com", [])


def test_tach_giu_thu_tu():
    ss = [Source(url=u) for u in ("https://a.vn/1", "https://facebook.com/p", "https://b.vn/2")]
    giu, mxh = tach_nguon_mxh(ss)
    assert [s.url for s in giu] == ["https://a.vn/1", "https://b.vn/2"] and len(mxh) == 1


def _nguon_tron():
    return [
        Source(url="https://www.facebook.com/fanpage/posts/1", title="CBAM", raw_text="Bài đăng về CBAM và thép...Read more", language=SourceLanguage.VI),
        Source(url="https://bao0.vn/bai", title="CBAM", raw_text="Nội dung bài 0 về CBAM và thép.", language=SourceLanguage.VI),
        Source(url="https://www.youtube.com/watch?v=x", title="CBAM", raw_text="Video CBAM thép", language=SourceLanguage.VI),
        Source(url="https://bao1.vn/bai", title="CBAM", raw_text="Nội dung bài 1 về CBAM và thép.", language=SourceLanguage.VI),
    ]


def _chay(monkeypatch, che_do):
    _tv._vo_hieu_tach_tu(monkeypatch)
    llm = FakeLLMClient(json_responses=[_tv._ke_hoach_mot_nhanh] + [_tx._rong] * 4 + [_tv._bao_cao])
    agent = _tv._agent(llm, FakeSearchProvider(default=_nguon_tron()), max_rounds=1)
    agent.config.search.nguon_mxh = che_do
    return agent.run("CBAM?"), _tx._url_da_doc(llm)


def test_loai_bo_khong_doc_nguon_mxh(monkeypatch):
    state, da_doc = _chay(monkeypatch, "loai_bo")
    assert sorted(da_doc) == ["https://bao0.vn/bai", "https://bao1.vn/bai"]
    assert len(state.sources) == 4, "vẫn giữ trong state.sources để kiểm được"
    assert state.extraction_stats is not None


def test_giu_nguyen_doc_ca_mxh(monkeypatch):
    _, da_doc = _chay(monkeypatch, "giu_nguyen")
    assert len(da_doc) == 4


def test_ho_so_nguon_gan_nhan_khong_uy_tin_truoc_domain_categories():
    from vi_research_agent.config import DomainCategory

    s = Source(id="s1", url="https://www.facebook.com/VnExpress/posts/1", domain="facebook.com")
    h = lap_ho_so_nguon([s], [], [], {"bao_chi": DomainCategory(nhan="báo chí", domains=["facebook.com"])})[0]
    assert h.phan_loai == "mang_xa_hoi" and h.nhan_phan_loai == NHAN_MXH


def test_danh_dau_khong_tinh_vao_eec():
    c1 = Claim(id="c1", text="x", evidence_ids=["e1", "e2"])
    c2 = Claim(id="c2", text="y", evidence_ids=["e3"])
    ev = [ExtractedEvidence(id=i, claim_id=c, source_id=s, quote="q") for i, c, s in
          (("e1", "c1", "bao"), ("e2", "c1", "fb"), ("e3", "c2", "fb"))]
    g = nx.Graph()
    for e in ev:
        g.add_node(e.id, source_id=e.source_id)
    m = {x.claim_id: x for x in evaluate_evidence([c1, c2], g, {}, bo_evidence_ids={"e2", "e3"})}
    assert m["c1"].raw_source_count == 1 and m["c1"].effective_evidence_count == 1.0
    assert m["c2"].effective_evidence_count == 0.0 and m["c2"].raw_source_count == 0
    m0 = {x.claim_id: x for x in evaluate_evidence([c1], g, {})}
    assert m0["c1"].raw_source_count == 2


def test_ap_dung_lai_offline_bo_bang_chung_mxh():
    """scripts/ap_dung_lai.py: bỏ bằng chứng MXH, câu chỉ dựa MXH bị bỏ, câu dựa
    thêm nguồn khác chỉ mất id MXH; EEC tính lại; không gọi API."""
    import importlib.util
    from pathlib import Path

    from vi_research_agent.config import load_config
    from vi_research_agent.models.schemas import BilingualReport, CitedStatement, PipelineState, ResearchPlan

    spec = importlib.util.spec_from_file_location("adl", Path(__file__).resolve().parents[1] / "scripts" / "ap_dung_lai.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    st = PipelineState()
    st.plan = ResearchPlan(original_query="q", sub_queries=[])
    st.sources = [Source(id="fb", url="https://facebook.com/p/1", raw_text="x"), Source(id="bao", url="https://bao.vn/1", raw_text="y")]
    st.claims = [Claim(id="c1", text="a", evidence_ids=["e1", "e2"]), Claim(id="c2", text="b", evidence_ids=["e3"])]
    st.evidence = [ExtractedEvidence(id="e1", claim_id="c1", source_id="bao", quote="q1"),
                   ExtractedEvidence(id="e2", claim_id="c1", source_id="fb", quote="q2"),
                   ExtractedEvidence(id="e3", claim_id="c2", source_id="fb", quote="q3")]
    st.report = BilingualReport(query="q", statements=[
        CitedStatement(text_vi="A.", text_en="", evidence_ids=["e1", "e2"], source_urls=["https://bao.vn/1", "https://facebook.com/p/1"]),
        CitedStatement(text_vi="B.", text_en="", evidence_ids=["e3"], source_urls=["https://facebook.com/p/1"]),
    ])
    cfg = load_config().model_copy(deep=True)
    cfg.search.nguon_mxh = "loai_bo"
    tk = m.ap_dung_offline(st, cfg)
    assert [e.id for e in st.evidence] == ["e1"] and tk["so_bang_chung_mxh"] == 2
    assert [s.text_vi for s in st.report.statements] == ["A."] and st.report.statements[0].evidence_ids == ["e1"]
    assert st.report.statements[0].source_urls == ["https://bao.vn/1"] and tk["so_cau_bo_vi_chi_dua_mxh"] == 1
    assert {x.claim_id: x.raw_source_count for x in st.metrics} == {"c1": 1}
