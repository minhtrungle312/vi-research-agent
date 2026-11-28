"""Kiểm thử từng tín hiệu phụ thuộc và việc dựng đồ thị/cụm (bước 4-5).

Không cần tải BGE-M3: các test dùng vector embedding tự tạo tay thay vì gọi
``EmbeddingModel.encode`` thật, vì logic cần kiểm chứng nằm ở ngưỡng so sánh
và cách kết hợp tín hiệu, không phải ở chất lượng của bản thân mô hình nhúng.
"""
import numpy as np

from vi_research_agent.config import EvidenceMergingConfig
from vi_research_agent.evidence.dependency_graph import (
    build_dependency_graph,
    detect_citation_or_quote,
    detect_common_source,
    detect_cross_lingual_equivalence,
    detect_near_duplicate_same_language,
    detect_republish_or_syndication,
    extract_clusters,
)
from vi_research_agent.models.schemas import (
    DependencySignal,
    ExtractedEvidence,
    Source,
    SourceLanguage,
)

_LONG_QUOTE = (
    "Chính sách thuế carbon mới được đề xuất sẽ ảnh hưởng đáng kể đến chi phí "
    "sản xuất của ngành thép trong nước theo báo cáo của bộ công thương."
)


def _make_config(**enabled) -> EvidenceMergingConfig:
    return EvidenceMergingConfig(
        same_language_similarity_threshold=0.90,
        cross_lingual_similarity_threshold=0.85,
        enable_signals=enabled,
    )


def test_near_duplicate_same_language_detected_above_threshold():
    source_a = Source(url="https://a.vn", language=SourceLanguage.VI)
    source_b = Source(url="https://b.vn", language=SourceLanguage.VI)
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="x", embedding=[1.0, 0.0]
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="y", embedding=[0.99, 0.01]
    )
    edges = detect_near_duplicate_same_language(
        [ev_a, ev_b], {source_a.id: source_a, source_b.id: source_b}, threshold=0.90
    )
    assert len(edges) == 1
    assert edges[0].weight > 0.9


def test_bang_chung_trung_khop_y_nguyen_khong_lam_vo_rang_buoc_weight():
    """Hai bài đăng lại y nguyên: dot product của vector trùng nhau ra
    ``1.0000000000000002`` do sai số dấu phẩy động, vượt ``le=1.0`` của
    ``DependencyEdge.weight`` và làm sập cả pipeline ở bước 4. Đây là ca thường
    gặp nhất của đồ thị phụ thuộc, không phải ca biên."""
    # Vector coi như đã chuẩn hoá L2, nhưng dot(vec, vec) = 1.0000000000000002.
    vec = [0.6, 0.8000000000000002]
    assert float(np.dot(vec, vec)) > 1.0, "vector mẫu không còn tràn: test mất ý nghĩa"
    source_a = Source(url="https://a.vn", language=SourceLanguage.VI)
    source_b = Source(url="https://b.vn", language=SourceLanguage.VI)
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="x", embedding=vec
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="y", embedding=list(vec)
    )

    edges = detect_near_duplicate_same_language(
        [ev_a, ev_b], {source_a.id: source_a, source_b.id: source_b}, threshold=0.90
    )

    assert len(edges) == 1
    assert edges[0].weight == 1.0


def test_near_duplicate_same_language_ignores_different_language_pairs():
    source_a = Source(url="https://a.vn", language=SourceLanguage.VI)
    source_b = Source(url="https://b.com", language=SourceLanguage.EN)
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="x", embedding=[1.0, 0.0]
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="y", embedding=[1.0, 0.0]
    )
    edges = detect_near_duplicate_same_language(
        [ev_a, ev_b], {source_a.id: source_a, source_b.id: source_b}, threshold=0.90
    )
    assert edges == []


def test_cross_lingual_equivalence_detected_for_different_languages():
    source_a = Source(url="https://a.vn", language=SourceLanguage.VI)
    source_b = Source(url="https://b.com", language=SourceLanguage.EN)
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="x", embedding=[1.0, 0.0]
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="y", embedding=[0.97, 0.02]
    )
    edges = detect_cross_lingual_equivalence(
        [ev_a, ev_b], {source_a.id: source_a, source_b.id: source_b}, threshold=0.85
    )
    assert len(edges) == 1


def test_citation_or_quote_detects_substring_quotes():
    source_a = Source(url="https://a.vn")
    source_b = Source(url="https://b.vn")
    ev_a = ExtractedEvidence(source_id=source_a.id, claim_id="c1", quote=_LONG_QUOTE)
    ev_b = ExtractedEvidence(
        source_id=source_b.id,
        claim_id="c1",
        quote=_LONG_QUOTE + " Đây là phần mở rộng thêm ở nguồn thứ hai.",
    )
    edges = detect_citation_or_quote(
        [ev_a, ev_b], {source_a.id: source_a, source_b.id: source_b}
    )
    assert len(edges) == 1


def test_republish_ignores_same_domain():
    source_a = Source(url="https://a.vn/bai-1", domain="a.vn")
    source_b = Source(url="https://a.vn/bai-2", domain="a.vn")
    ev_a = ExtractedEvidence(source_id=source_a.id, claim_id="c1", quote=_LONG_QUOTE)
    ev_b = ExtractedEvidence(source_id=source_b.id, claim_id="c1", quote=_LONG_QUOTE)
    edges = detect_republish_or_syndication(
        [ev_a, ev_b], {source_a.id: source_a, source_b.id: source_b}
    )
    assert edges == []  # cùng domain không tính là "đăng lại chéo trang"


def test_republish_detects_cross_domain_overlap():
    source_a = Source(url="https://a.vn", domain="a.vn")
    source_b = Source(url="https://b.vn", domain="b.vn")
    shared_sentence = _LONG_QUOTE + ". " + _LONG_QUOTE  # >15 ký tự, lặp lại để đủ overlap
    ev_a = ExtractedEvidence(source_id=source_a.id, claim_id="c1", quote=shared_sentence)
    ev_b = ExtractedEvidence(source_id=source_b.id, claim_id="c1", quote=shared_sentence)
    edges = detect_republish_or_syndication(
        [ev_a, ev_b], {source_a.id: source_a, source_b.id: source_b}
    )
    assert len(edges) == 1


def test_build_dependency_graph_respects_disabled_signals():
    source_a = Source(url="https://a.vn", language=SourceLanguage.VI)
    source_b = Source(url="https://b.vn", language=SourceLanguage.VI)
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="x", embedding=[1.0, 0.0]
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="y", embedding=[0.99, 0.01]
    )
    config = _make_config(near_duplicate_same_language=False)
    graph, edges = build_dependency_graph([ev_a, ev_b], [source_a, source_b], config)
    assert edges == []
    assert not graph.has_edge(ev_a.id, ev_b.id)


def test_common_source_links_two_articles_with_no_text_overlap():
    """Ca mà bốn tín hiệu kia trượt về nguyên lý: câu chữ khác hẳn nhau.

    Hai bài cùng dẫn một công bố của Cục Thống kê, viết lại bằng câu hoàn
    toàn khác — không có cặp câu trùng, không có quote chứa quote, và nếu
    không có embedding thì cả hai tín hiệu cosine cũng không phát biểu gì.
    """
    source_a = Source(
        url="https://a.vn",
        domain="a.vn",
        language=SourceLanguage.VI,
        raw_text=(
            "Kinh tế trong nước tiếp tục đà phục hồi. Theo số liệu Cục Thống kê "
            "công bố ngày 3/7/2026, tổng sản phẩm trong nước sáu tháng tăng "
            "8,18% so với cùng kỳ năm trước."
        ),
    )
    source_b = Source(
        url="https://b.vn",
        domain="b.vn",
        language=SourceLanguage.VI,
        raw_text=(
            "Đà tăng trưởng nửa đầu năm đạt 8,18%, mức cao nhất trong nhiều năm, "
            "Cục Thống kê cho biết hôm 3/7/2026 tại buổi họp báo thường kỳ."
        ),
    )
    ev_a = ExtractedEvidence(
        source_id=source_a.id,
        claim_id="c1",
        quote="tổng sản phẩm trong nước sáu tháng tăng 8,18% so với cùng kỳ năm trước",
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id,
        claim_id="c1",
        quote="Đà tăng trưởng nửa đầu năm đạt 8,18%, mức cao nhất trong nhiều năm",
    )
    sources = {source_a.id: source_a, source_b.id: source_b}

    assert detect_near_duplicate_same_language([ev_a, ev_b], sources, threshold=0.90) == []
    assert detect_republish_or_syndication([ev_a, ev_b], sources) == []
    assert detect_citation_or_quote([ev_a, ev_b], sources) == []

    edges = detect_common_source(
        [ev_a, ev_b], sources, weight=0.90, context_window=400
    )
    assert len(edges) == 1
    assert edges[0].signal is DependencySignal.COMMON_SOURCE
    assert edges[0].weight == 0.90
    assert "8,18" in edges[0].detail


def test_common_source_does_not_link_unrelated_evidence():
    source_a = Source(url="https://a.vn", raw_text="Người dân phản ánh ùn tắc kéo dài.")
    source_b = Source(url="https://b.vn", raw_text="Giá vé máy bay dịp lễ tăng nhẹ.")
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="Người dân phản ánh ùn tắc kéo dài."
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="Giá vé máy bay dịp lễ tăng nhẹ."
    )
    edges = detect_common_source(
        [ev_a, ev_b],
        {source_a.id: source_a, source_b.id: source_b},
        weight=0.90,
        context_window=400,
    )
    assert edges == []


def test_common_source_forms_a_clique_so_cluster_stays_connected():
    """N bài cùng nguồn gốc phải thành ĐÚNG MỘT thành phần liên thông.

    Tín hiệu này là quan hệ lớp tương đương, không phải quan hệ từng cặp —
    nối đủ clique mới khớp với cách ``extract_clusters`` phân hoạch cụm và
    cách ``cluster_design_effect`` áp design effect theo cụm.
    """
    sources, evidence = {}, []
    for i, phrasing in enumerate(
        [
            "Báo cáo nêu tại Công văn 412/TTg-TCCV yêu cầu sơ kết.",
            "Công văn 412/TTg-TCCV đặt ra thời hạn cụ thể cho các địa phương.",
            "Theo Công văn số 412/TTg-TCCV, việc sơ kết phải hoàn tất trong năm.",
        ]
    ):
        source = Source(url=f"https://s{i}.vn", domain=f"s{i}.vn", raw_text=phrasing)
        sources[source.id] = source
        evidence.append(
            ExtractedEvidence(source_id=source.id, claim_id="c1", quote=phrasing)
        )

    edges = detect_common_source(evidence, sources, weight=0.90, context_window=400)
    assert len(edges) == 3  # đủ 3 cặp của clique 3 đỉnh

    config = _make_config(
        common_source=True,
        near_duplicate_same_language=False,
        republish_or_syndication=False,
        citation_or_quote=False,
        cross_lingual_equivalence=False,
    )
    graph, _ = build_dependency_graph(evidence, list(sources.values()), config)
    clusters = extract_clusters(graph, "c1")
    assert [len(c.evidence_ids) for c in clusters] == [3]


def test_common_source_can_be_disabled_for_ablation():
    source_a = Source(url="https://a.vn", raw_text="Nghị định 12/2026/NĐ-CP quy định.")
    source_b = Source(url="https://b.vn", raw_text="Theo Nghị định 12/2026/NĐ-CP.")
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="Nghị định 12/2026/NĐ-CP quy định."
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="Theo Nghị định 12/2026/NĐ-CP."
    )
    config = _make_config(
        common_source=False,
        near_duplicate_same_language=False,
        republish_or_syndication=False,
        citation_or_quote=False,
        cross_lingual_equivalence=False,
    )
    _, edges = build_dependency_graph([ev_a, ev_b], [source_a, source_b], config)
    assert edges == []


def test_common_source_context_window_limits_scope():
    """Dấu hiệu nằm quá xa quote thì không được tính là cùng nguồn gốc.

    Hai bài có thể cùng nhắc một văn bản luật ở đoạn không liên quan tới
    nhận định đang xét; cửa sổ hẹp là cách chặn kiểu nối cạnh đó.
    """
    filler = "Nội dung không liên quan. " * 60  # ~1.500 ký tự
    quote = "Địa phương phải hoàn tất việc sắp xếp trong quý tới."
    source_a = Source(
        url="https://a.vn",
        raw_text="Công văn 412/TTg-TCCV được ban hành. " + filler + quote,
    )
    source_b = Source(
        url="https://b.vn",
        raw_text="Công văn 412/TTg-TCCV nêu rõ yêu cầu. " + filler + quote,
    )
    ev_a = ExtractedEvidence(source_id=source_a.id, claim_id="c1", quote=quote)
    ev_b = ExtractedEvidence(source_id=source_b.id, claim_id="c1", quote=quote)
    sources = {source_a.id: source_a, source_b.id: source_b}

    near = detect_common_source(evidence_list := [ev_a, ev_b], sources, weight=0.9, context_window=2000)
    far = detect_common_source(evidence_list, sources, weight=0.9, context_window=100)
    assert len(near) == 1
    assert far == []


def test_common_source_falls_back_to_quote_when_raw_text_missing():
    """Nguồn không có raw_text (ví dụ chỉ lấy được snippet) vẫn phải hoạt động."""
    source_a = Source(url="https://a.vn")
    source_b = Source(url="https://b.vn")
    ev_a = ExtractedEvidence(
        source_id=source_a.id, claim_id="c1", quote="Theo Công văn 412/TTg-TCCV."
    )
    ev_b = ExtractedEvidence(
        source_id=source_b.id, claim_id="c1", quote="Công văn 412/TTg-TCCV nêu rõ."
    )
    edges = detect_common_source(
        [ev_a, ev_b],
        {source_a.id: source_a, source_b.id: source_b},
        weight=0.90,
        context_window=400,
    )
    assert len(edges) == 1


def test_extract_clusters_groups_connected_evidence():
    source_a = Source(url="https://a.vn")
    source_b = Source(url="https://b.vn")
    source_c = Source(url="https://c.vn")
    ev_a = ExtractedEvidence(source_id=source_a.id, claim_id="c1", quote="x")
    ev_b = ExtractedEvidence(source_id=source_b.id, claim_id="c1", quote="y")
    ev_c = ExtractedEvidence(source_id=source_c.id, claim_id="c1", quote="z")

    config = _make_config(
        citation_or_quote=True,
        near_duplicate_same_language=False,
        republish_or_syndication=False,
        cross_lingual_equivalence=False,
    )
    ev_a.quote = _LONG_QUOTE
    ev_b.quote = _LONG_QUOTE + " thêm chút nội dung khác biệt ở cuối câu."

    graph, _ = build_dependency_graph(
        [ev_a, ev_b, ev_c], [source_a, source_b, source_c], config
    )
    clusters = extract_clusters(graph, "c1")
    sizes = sorted(len(c.evidence_ids) for c in clusters)
    assert sizes == [1, 2]  # {ev_a, ev_b} trùng nhau, ev_c đứng riêng
