"""Test tín hiệu phụ thuộc theo danh mục tài liệu tham khảo.

Tín hiệu này khác năm tín hiệu còn lại ở chỗ có ground truth (nhà xuất bản
khai báo, không suy đoán từ câu chữ), nên điều phải pin là nó KHÔNG được
"rộng tay": hai bài cùng dẫn một bài thứ ba không phải quan hệ phụ thuộc theo
định nghĩa của tín hiệu này.
"""

from __future__ import annotations

from vi_research_agent.config import EvidenceMergingConfig
from vi_research_agent.evidence.dependency_graph import (
    build_dependency_graph,
    detect_citation_metadata,
)
from vi_research_agent.models.schemas import (
    DependencySignal,
    ExtractedEvidence,
    Source,
    SourceType,
)

W_A = "https://openalex.org/W1000000001"
W_B = "https://openalex.org/W1000000002"
W_NEN = "https://openalex.org/W9000000009"


def _paper(external: list[str], referenced: list[str]) -> Source:
    return Source(
        url=external[0],
        title="paper",
        raw_text="noi dung",
        source_type=SourceType.SCHOLARLY,
        external_ids=external,
        referenced_ids=referenced,
    )


def _bc(source: Source, quote: str = "mot cau bang chung") -> ExtractedEvidence:
    return ExtractedEvidence(source_id=source.id, claim_id="C1", quote=quote)


def test_sinh_canh_khi_bai_nay_trich_dan_bai_kia() -> None:
    a = _paper([W_A], [])
    b = _paper([W_B], [W_A])
    bc_a, bc_b = _bc(a), _bc(b)

    canh = detect_citation_metadata([bc_a, bc_b], {a.id: a, b.id: b})

    assert len(canh) == 1
    assert canh[0].signal is DependencySignal.CITATION_METADATA
    assert canh[0].weight == 1.0
    assert W_A in canh[0].detail


def test_khong_phu_thuoc_vao_chieu_trich_dan() -> None:
    """Cạnh vô hướng: với mục đích đếm bằng chứng độc lập thì ai dẫn ai không
    quan trọng, chỉ cần hai bên không phải hai quan sát độc lập."""
    a = _paper([W_A], [W_B])
    b = _paper([W_B], [])
    assert len(detect_citation_metadata([_bc(a), _bc(b)], {a.id: a, b.id: b})) == 1


def test_khop_duoc_khi_hai_ben_dung_dang_dinh_danh_khac_nhau() -> None:
    """Bài A khai cả OpenAlex id và DOI; bài B dẫn A bằng DOI trần."""
    doi = "10.1016/j.enpol.2024.114001"
    a = _paper([W_A, doi], [])
    b = _paper([W_B], [doi])
    assert len(detect_citation_metadata([_bc(a), _bc(b)], {a.id: a, b.id: b})) == 1


def test_cung_dan_mot_bai_thu_ba_thi_khong_sinh_canh() -> None:
    """Đồng trích dẫn KHÔNG phải phụ thuộc: trong văn liệu khoa học, cùng dẫn
    một công trình nền là chuyện thường và không làm mất tính độc lập. Quan hệ
    cùng nguồn gốc (nếu có) thuộc ``detect_common_source``."""
    a = _paper([W_A], [W_NEN])
    b = _paper([W_B], [W_NEN])
    assert detect_citation_metadata([_bc(a), _bc(b)], {a.id: a, b.id: b}) == []


def test_nguon_bao_khong_co_dinh_danh_thi_khong_sinh_canh() -> None:
    """Nguồn web không có external_ids/referenced_ids — tín hiệu này phải im
    lặng thay vì khớp rỗng-với-rỗng thành một cạnh."""
    a = Source(url="https://bao-a.vn/1", raw_text="x")
    b = Source(url="https://bao-b.vn/1", raw_text="y")
    assert detect_citation_metadata([_bc(a), _bc(b)], {a.id: a, b.id: b}) == []


def test_cat_bo_duoc_tin_hieu_qua_cau_hinh() -> None:
    """Thí nghiệm cắt bỏ (mục 5.4) phải tắt riêng được tín hiệu này khỏi
    ``citation_or_quote`` — đó là lý do nó là một giá trị enum riêng."""
    a = _paper([W_A], [])
    b = _paper([W_B], [W_A])
    bc_a, bc_b = _bc(a), _bc(b)
    cfg = EvidenceMergingConfig(enable_signals={"citation_metadata": False})

    _, canh = build_dependency_graph([bc_a, bc_b], [a, b], cfg)

    assert [c for c in canh if c.signal is DependencySignal.CITATION_METADATA] == []
