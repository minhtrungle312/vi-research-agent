"""Nhận diện ngôn ngữ theo đoạn văn (preprocessing/ngon_ngu.py).

Các câu lấy theo dạng gặp thật trong run 17/10/2026 và 07/11/2026.
"""
import pytest

from vi_research_agent.evidence.dependency_graph import detect_cross_lingual_equivalence
from vi_research_agent.models.schemas import ExtractedEvidence, Source, SourceLanguage
from vi_research_agent.preprocessing.ngon_ngu import (
    ngon_ngu_bang_chung,
    ngon_ngu_trich_dan,
    nhan_dien_ngon_ngu,
)

VI, EN, OT = SourceLanguage.VI, SourceLanguage.EN, SourceLanguage.OTHER


@pytest.mark.parametrize(
    "cau, mong_doi",
    [
        ("Xuất khẩu thép sang EU giảm 8,18% trong quý đầu.", VI),
        ("Bộ Công Thương ban hành đề án ứng phó CBAM.", VI),
        ("As of 1 January 2026, CBAM is applicable to imports of iron and steel.", EN),
        ("Hoà Phát said its exports to the EU fell in 2025.", EN),
        ("Vietnam is a developing country, with a large labor market.", EN),
        ("Le mécanisme d'ajustement carbone aux frontières de l'Union.", OT),
        ("Xuat khau thep sang EU giam manh trong quy dau", OT),
        ("2.08 triệu", VI),
        ("CN 7210 — 1.04", OT),
        ("", OT),
    ],
)
def test_nhan_dien(cau, mong_doi):
    assert nhan_dien_ngon_ngu(cau) == mong_doi


def test_khong_nhan_dien_duoc_thi_lui_ve_nhan_nguon():
    assert ngon_ngu_trich_dan("CN 7210 — 1.04", EN) == EN
    assert ngon_ngu_trich_dan("The EU will apply CBAM to steel from 2026.", VI) == EN


def test_run_cu_khong_co_ngon_ngu_trich_dan_thi_dung_nhan_nguon():
    ev = ExtractedEvidence(source_id="s", claim_id="c", quote="x")
    assert ngon_ngu_bang_chung(ev, Source(id="s", url="u", language=VI)) == VI


def test_cap_xuyen_ngu_duoc_xet_khi_trang_bi_gan_other():
    """Trước 07/11/2026: trang tiếng Anh gán 'other' bị loại khỏi tín hiệu
    xuyên ngữ, nên bản dịch Việt–Anh của cùng một tin không bao giờ nối cạnh."""
    nguon = {
        "vi": Source(id="vi", url="https://a.vn", language=VI),
        "en": Source(id="en", url="https://b.com", language=OT),
    }
    v = [1.0, 0.0, 0.0]
    a = ExtractedEvidence(source_id="vi", claim_id="c", quote="q", embedding=v, language=VI)
    b = ExtractedEvidence(source_id="en", claim_id="c", quote="q", embedding=v, language=EN)
    canh = detect_cross_lingual_equivalence([a, b], nguon, threshold=0.8)
    assert len(canh) == 1 and "vi<->en" in canh[0].detail
