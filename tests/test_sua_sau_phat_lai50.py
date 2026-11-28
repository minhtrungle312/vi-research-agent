"""Sửa sau đánh giá phat_lai50 (13/11/2026)."""
import pytest
from fakes import FakeLLMClient

from vi_research_agent.evidence.conflict import gan_nhom_chu_de
from vi_research_agent.export.markdown import _cau_do_tin_cay
from vi_research_agent.models.schemas import EvidenceConflict, EvidenceMetrics, ExtractedEvidence, ResearchPlan, SubQuery
from vi_research_agent.report.sections import dat_tieu_de_muc


def _m(n, eec, don):
    return EvidenceMetrics(claim_id="c", raw_source_count=n, effective_evidence_count=eec,
                           independence_ratio=eec / n, don_nguon_goc=don)


# --- dòng độ tin cậy ----------------------------------------------------------

def test_kieu_cu_giu_nguyen():
    assert _cau_do_tin_cay(_m(7, 2.3, True)) == (
        "Độ tin cậy: 7 nguồn, tương đương 2.3 nguồn độc lập (khoảng 4.7 nguồn trùng nội dung "
        "với nguồn khác) — ⚠ cả 7 nguồn cùng dẫn về một nguồn gốc.")


def test_ro_rang_ghi_so_nguon_cau_trich():
    c = _cau_do_tin_cay(_m(7, 4.0, False), kieu="ro_rang", so_nguon_cau=3, nguong=3)
    assert c.startswith("Độ tin cậy của nhận định: 7 nguồn (câu trên trích 3), tương đương 4.0")
    assert "⚠" not in c
    assert "câu trên trích" not in _cau_do_tin_cay(_m(3, 3.0, False), kieu="ro_rang", so_nguon_cau=3)


def test_ro_rang_khong_tu_mau_thuan():
    lien_he = _cau_do_tin_cay(_m(7, 2.3, True), kieu="ro_rang", nguong=3)
    assert "cùng dẫn về một nguồn gốc" not in lien_he
    assert "có liên hệ với nhau" in lien_he and "chưa đủ 3 nguồn độc lập" in lien_he
    mot_goc = _cau_do_tin_cay(_m(5, 1.1, True), kieu="ro_rang")
    assert "cả 5 nguồn cùng dẫn về một nguồn gốc" in mot_goc and "1.1" not in mot_goc


# --- gộp theo chủ đề: chung trích dẫn -----------------------------------------

def _ev(i, src, q, vec=None):
    return ExtractedEvidence(id=f"e{i}", claim_id=f"c{i}", source_id=src, quote=q, embedding=vec)


def test_gop_chung_trich_dan_cung_loai():
    ev = [_ev(0, "s1", "Ngưỡng 500 triệu đồng", [1, 0, 0]), _ev(1, "s2", "Ngưỡng 1 tỷ", [0, 1, 0]),
          _ev(2, "s1", "ngưỡng  500 triệu đồng", [1, 0, 0.01]), _ev(3, "s3", "Không thuế", [0, 0, 1]),
          _ev(4, "s4", "Khác hẳn", [0.5, 0.5, 0])]
    cf = [EvidenceConflict(id="x", evidence_id_a="e0", evidence_id_b="e1", loai="so_lieu"),
          EvidenceConflict(id="y", evidence_id_a="e2", evidence_id_b="e3", loai="so_lieu"),   # cùng trích s1
          EvidenceConflict(id="z", evidence_id_a="e2", evidence_id_b="e4", loai="thoi_diem")]  # khác loại
    assert gan_nhom_chu_de(cf, ev) == 3
    assert gan_nhom_chu_de(cf, ev, chung_trich_dan=True) == 2
    assert cf[0].nhom == cf[1].nhom != cf[2].nhom


# --- tiêu đề: thử lại khi rỗng -------------------------------------------------

PLAN = ResearchPlan(original_query="Lương giáo viên 2026?", sub_queries=[SubQuery(id="a", text="teacher salary law", priority=1)])


def test_tieu_de_thu_lai_khi_rong():
    llm = FakeLLMClient(json_responses=[{}, {"tieu_de": [{"id": "a", "tieu_de": "Lương nhà giáo theo luật mới"}]}])
    assert dat_tieu_de_muc(PLAN, llm) == {"a": "Lương nhà giáo theo luật mới"}


def test_tieu_de_hai_lan_rong_thi_bo():
    assert dat_tieu_de_muc(PLAN, FakeLLMClient(json_responses=[{}, {}])) == {}
