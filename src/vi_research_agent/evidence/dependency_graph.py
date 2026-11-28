"""Dựng đồ thị phụ thuộc giữa các bằng chứng của một Claim.

Mỗi đỉnh là một ``ExtractedEvidence``; cạnh thể hiện một tín hiệu phụ thuộc
(``DependencySignal``) giữa hai bằng chứng — nội dung gần giống, đăng lại,
dẫn lại cùng nguồn gốc, hoặc tương đương qua biên dịch (mục 5.4 proposal).

Mỗi tín hiệu là một hàm ``detect_*`` độc lập, bật/tắt được qua
``evidence_merging.enable_signals`` trong config — phục vụ trực tiếp thí
nghiệm cắt bỏ (ablation) mô tả ở mục 5.4/7 của proposal: so sánh EEC/IR khi
bật lần lượt từng tín hiệu so với khi dùng đủ cả năm.

Bốn tín hiệu đầu đo mức GIỐNG NHAU giữa hai bằng chứng (cosine embedding,
trùng câu, quote chứa quote). Tín hiệu thứ năm ``common_source`` khác về bản
chất: nó đối chiếu khoá nguồn gốc rút từ văn bản để bắt hai bài viết độc
lập, câu chữ khác hẳn, nhưng cùng dẫn lại một tài liệu gốc không có trong
tập bằng chứng — dạng phụ thuộc mà bốn tín hiệu kia trượt về nguyên lý.
"""
from __future__ import annotations

from typing import Optional

from itertools import combinations

import networkx as nx

from ..config import EvidenceMergingConfig
from ..models.schemas import (
    DependencyEdge,
    DependencySignal,
    EvidenceCluster,
    ExtractedEvidence,
    Source,
    SourceLanguage,
)
from .origin_cues import extract_origin_keys
from ..preprocessing.ngon_ngu import ngon_ngu_bang_chung
from .similarity import is_near_duplicate

# Tỉ lệ trùng lặp ký tự (Jaccard trên tập câu) coi là "đăng lại nguyên văn".
# Ngưỡng tách biệt với ngưỡng tương đồng embedding vì đây là so khớp văn bản
# thô, nhạy với việc sao chép gần như nguyên văn giữa các trang đăng lại tin.
_SYNDICATION_TEXT_OVERLAP_THRESHOLD = 0.6
_MIN_QUOTE_LENGTH_FOR_CITATION_SIGNAL = 40


def _sentence_set(text: str) -> set[str]:
    return {s.strip().lower() for s in text.split(".") if len(s.strip()) > 15}


def _trong_so(score: float, threshold: float, co_gian: bool) -> float:
    """Cosine thô (cũ) hoặc co giãn về [0, 1] trên khoảng [ngưỡng, 1] (L2/A7)."""
    if not co_gian:
        return score
    if threshold >= 1.0:
        return 0.0
    return max(0.0, min(1.0, (score - threshold) / (1.0 - threshold)))


def detect_near_duplicate_same_language(
    evidence: list[ExtractedEvidence], sources: dict[str, Source], threshold: float,
    co_gian: bool = False,
) -> list[DependencyEdge]:
    """Trùng lặp trong cùng ngôn ngữ dựa trên độ tương đồng embedding."""
    edges: list[DependencyEdge] = []
    for a, b in combinations(evidence, 2):
        if a.embedding is None or b.embedding is None:
            continue
        lang_a = ngon_ngu_bang_chung(a, sources.get(a.source_id))
        lang_b = ngon_ngu_bang_chung(b, sources.get(b.source_id))
        if lang_a != lang_b or lang_a == SourceLanguage.OTHER:
            continue
        is_dup, score = is_near_duplicate(
            a.embedding,
            b.embedding,
            lang_a,
            lang_b,
            same_language_threshold=threshold,
            cross_lingual_threshold=1.1,  # vô hiệu hoá nhánh xuyên ngôn ngữ ở đây
        )
        if is_dup:
            edges.append(
                DependencyEdge(
                    source_a=a.id,
                    source_b=b.id,
                    signal=DependencySignal.NEAR_DUPLICATE_SAME_LANGUAGE,
                    weight=_trong_so(score, threshold, co_gian),
                    detail=f"cosine={score:.3f}",
                )
            )
    return edges


def detect_republish_or_syndication(
    evidence: list[ExtractedEvidence], sources: dict[str, Source]
) -> list[DependencyEdge]:
    """Đăng lại/sao chép: hai nguồn khác domain nhưng trùng phần lớn câu văn.

    Đây là tín hiệu bổ sung cho ``near_duplicate_same_language``: embedding có
    thể coi hai bản diễn giải lại là tương đồng cao nhưng không hẳn là "đăng
    lại"; so khớp câu trực tiếp nắm bắt trường hợp sao chép gần như nguyên
    văn mà PhoBERT (Nguyen & Nguyen, 2020) từng phải khử trùng lặp ở mức kho
    ngữ liệu.
    """
    edges: list[DependencyEdge] = []
    for a, b in combinations(evidence, 2):
        domain_a = sources[a.source_id].domain
        domain_b = sources[b.source_id].domain
        if domain_a and domain_b and domain_a == domain_b:
            continue  # cùng domain không tính là "đăng lại chéo trang"
        sentences_a, sentences_b = _sentence_set(a.quote), _sentence_set(b.quote)
        if not sentences_a or not sentences_b:
            continue
        overlap = len(sentences_a & sentences_b) / len(sentences_a | sentences_b)
        if overlap >= _SYNDICATION_TEXT_OVERLAP_THRESHOLD:
            edges.append(
                DependencyEdge(
                    source_a=a.id,
                    source_b=b.id,
                    signal=DependencySignal.REPUBLISH_OR_SYNDICATION,
                    weight=overlap,
                    detail=f"sentence_jaccard={overlap:.3f}",
                )
            )
    return edges


def detect_citation_or_quote(
    evidence: list[ExtractedEvidence], sources: dict[str, Source]
) -> list[DependencyEdge]:
    """Một bằng chứng trích dẫn/dẫn lại nguyên văn bằng chứng kia.

    Cài đặt tối giản: coi là có quan hệ dẫn nguồn nếu quote (đủ dài để tránh
    trùng ngẫu nhiên) của một bên xuất hiện gần như nguyên văn trong quote
    của bên còn lại.
    """
    edges: list[DependencyEdge] = []
    for a, b in combinations(evidence, 2):
        quote_a, quote_b = a.quote.strip().lower(), b.quote.strip().lower()
        if (
            len(quote_a) < _MIN_QUOTE_LENGTH_FOR_CITATION_SIGNAL
            or len(quote_b) < _MIN_QUOTE_LENGTH_FOR_CITATION_SIGNAL
        ):
            continue
        shorter, longer = sorted([quote_a, quote_b], key=len)
        if shorter in longer:
            edges.append(
                DependencyEdge(
                    source_a=a.id,
                    source_b=b.id,
                    signal=DependencySignal.CITATION_OR_QUOTE,
                    weight=0.95,
                    detail="quote chứa trong quote còn lại",
                )
            )
    return edges


def detect_cross_lingual_equivalence(
    evidence: list[ExtractedEvidence], sources: dict[str, Source], threshold: float,
    co_gian: bool = False,
) -> list[DependencyEdge]:
    """Hai tài liệu khác ngôn ngữ nhưng thực chất là hai phiên bản của cùng
    một thông tin (điểm mở rộng của đề án, mục 4.2 proposal)."""
    edges: list[DependencyEdge] = []
    for a, b in combinations(evidence, 2):
        if a.embedding is None or b.embedding is None:
            continue
        lang_a = ngon_ngu_bang_chung(a, sources.get(a.source_id))
        lang_b = ngon_ngu_bang_chung(b, sources.get(b.source_id))
        if lang_a == lang_b or SourceLanguage.OTHER in (lang_a, lang_b):
            continue
        is_dup, score = is_near_duplicate(
            a.embedding,
            b.embedding,
            lang_a,
            lang_b,
            same_language_threshold=1.1,  # vô hiệu hoá nhánh cùng ngôn ngữ ở đây
            cross_lingual_threshold=threshold,
        )
        if is_dup:
            edges.append(
                DependencyEdge(
                    source_a=a.id,
                    source_b=b.id,
                    signal=DependencySignal.CROSS_LINGUAL_EQUIVALENCE,
                    weight=_trong_so(score, threshold, co_gian),
                    detail=f"cosine={score:.3f} ({lang_a.value}<->{lang_b.value})",
                )
            )
    return edges


def _origin_context(
    evidence: ExtractedEvidence, source: Source | None, window: int
) -> str:
    """Quote cộng một cửa sổ văn bản hai bên trong ``raw_text``.

    Lý do không chỉ dùng quote: câu ghi nguồn ("theo số liệu Cục Thống kê
    công bố ngày 3/7") hầu như luôn nằm ở câu liền kề, không nằm trong câu
    được trích làm bằng chứng. Lý do không quét cả bài: hai bài có thể cùng
    nhắc một văn bản luật ở đoạn không liên quan tới nhận định đang xét.
    """
    if source is None or not source.raw_text or window <= 0:
        return evidence.quote
    raw = source.raw_text
    position = raw.lower().find(evidence.quote.strip().lower())
    if position < 0:
        return evidence.quote
    start = max(0, position - window)
    end = min(len(raw), position + len(evidence.quote) + window)
    return raw[start:end]


def detect_common_source(
    evidence: list[ExtractedEvidence],
    sources: dict[str, Source],
    *,
    weight: float,
    context_window: int,
) -> list[DependencyEdge]:
    """Hai bằng chứng cùng dẫn lại một tài liệu gốc KHÔNG có trong tập bằng chứng.

    Đây là tín hiệu duy nhất không so sánh hai bằng chứng trực tiếp với nhau.
    Bốn tín hiệu kia đều đo mức giống nhau về văn bản, nên đều trượt trường
    hợp hai phóng viên viết hai bài khác hẳn câu chữ từ cùng một công bố —
    trong khi về mặt bằng chứng hai bài đó không phải hai xác nhận độc lập.

    Cài đặt theo lối **phân lớp**: rút khoá nguồn gốc của từng bằng chứng
    (``origin_cues.extract_origin_keys``), nhóm theo khoá, rồi nối clique
    trong mỗi nhóm — nhờ vậy N bài cùng một nguồn gốc tạo đúng một thành
    phần liên thông, khớp với cách ``extract_clusters`` phân hoạch cụm.
    """
    keys_by_evidence = {
        item.id: extract_origin_keys(
            _origin_context(item, sources.get(item.source_id), context_window)
        )
        for item in evidence
    }

    edges: list[DependencyEdge] = []
    for a, b in combinations(evidence, 2):
        shared = keys_by_evidence[a.id] & keys_by_evidence[b.id]
        if not shared:
            continue
        edges.append(
            DependencyEdge(
                source_a=a.id,
                source_b=b.id,
                signal=DependencySignal.COMMON_SOURCE,
                weight=weight,
                # Ghi lại khoá đã khớp để (a) truy vết được vì sao hai bài bị
                # coi là phụ thuộc, và (b) chạy ablation theo từng loại khoá
                # (vb/so/cq) từ log mà không cần chạy lại pipeline.
                detail="khoá gốc: " + ", ".join(sorted(shared)),
            )
        )
    return edges


_SIGNAL_DETECTORS = {
    DependencySignal.NEAR_DUPLICATE_SAME_LANGUAGE: "near_duplicate_same_language",
    DependencySignal.REPUBLISH_OR_SYNDICATION: "republish_or_syndication",
    DependencySignal.CITATION_OR_QUOTE: "citation_or_quote",
    DependencySignal.CROSS_LINGUAL_EQUIVALENCE: "cross_lingual_equivalence",
    DependencySignal.COMMON_SOURCE: "common_source",
}


def detect_citation_metadata(
    evidence: list[ExtractedEvidence], sources: dict[str, Source]
) -> list[DependencyEdge]:
    """Một công bố trích dẫn công bố kia, theo danh mục tài liệu tham khảo.

    Khác mọi tín hiệu còn lại của đồ thị: quan hệ này do nhà xuất bản khai báo
    (``Source.referenced_ids`` lấy từ ``referenced_works`` của OpenAlex) chứ
    không suy ra từ độ tương đồng hay khoá nguồn gốc, nên không có dương tính
    giả — vì vậy trọng số 1.0 và không có tham số ngưỡng nào.

    Chiều trích dẫn bị bỏ qua (cạnh vô hướng như các tín hiệu khác): với mục
    đích đếm bằng chứng độc lập, "B dẫn A" nghĩa là B không phải một quan sát
    độc lập về nội dung lấy từ A, bất kể ai dẫn ai.

    Lưu ý về ý nghĩa: hai paper cùng dẫn một paper thứ ba KHÔNG sinh cạnh ở
    đây — đó là quan hệ cùng nguồn gốc, thuộc ``detect_common_source``, và
    trong văn liệu khoa học thì việc cùng dẫn một công trình nền là chuyện
    thường, không kéo theo mất tính độc lập.
    """
    edges: list[DependencyEdge] = []
    for a, b in combinations(evidence, 2):
        source_a, source_b = sources.get(a.source_id), sources.get(b.source_id)
        if source_a is None or source_b is None:
            continue
        refs_a = set(source_a.referenced_ids)
        refs_b = set(source_b.referenced_ids)
        hit = set(source_a.external_ids) & refs_b or set(source_b.external_ids) & refs_a
        if not hit:
            continue
        edges.append(
            DependencyEdge(
                source_a=a.id,
                source_b=b.id,
                signal=DependencySignal.CITATION_METADATA,
                weight=1.0,
                detail=f"trích dẫn tường minh: {sorted(hit)[0]}",
            )
        )
    return edges


def build_dependency_graph(
    evidence: list[ExtractedEvidence],
    sources: list[Source],
    config: EvidenceMergingConfig,
) -> tuple[nx.Graph, list[DependencyEdge]]:
    """Trả về (đồ thị networkx, danh sách cạnh thô) cho một tập bằng chứng.

    Khi nhiều tín hiệu cùng phát hiện quan hệ giữa một cặp, trọng số cạnh
    trong đồ thị lấy giá trị lớn nhất (một tín hiệu mạnh đã đủ để coi là phụ
    thuộc); danh sách cạnh thô vẫn giữ đầy đủ để phục vụ log/ablation.
    """
    source_by_id = {s.id: s for s in sources}
    enabled = config.enable_signals

    all_edges: list[DependencyEdge] = []
    if enabled.get("near_duplicate_same_language", True):
        all_edges += detect_near_duplicate_same_language(
            evidence, source_by_id, config.same_language_similarity_threshold,
            co_gian=getattr(config, "trong_so_nhung", "cosine_tho") == "co_gian",
        )
    if enabled.get("republish_or_syndication", True):
        all_edges += detect_republish_or_syndication(evidence, source_by_id)
    if enabled.get("citation_or_quote", True):
        all_edges += detect_citation_or_quote(evidence, source_by_id)
    if enabled.get("citation_metadata", True):
        all_edges += detect_citation_metadata(evidence, source_by_id)
    if enabled.get("cross_lingual_equivalence", True):
        all_edges += detect_cross_lingual_equivalence(
            evidence, source_by_id, config.cross_lingual_similarity_threshold,
            co_gian=getattr(config, "trong_so_nhung", "cosine_tho") == "co_gian",
        )
    if enabled.get("common_source", True):
        all_edges += detect_common_source(
            evidence,
            source_by_id,
            weight=config.common_source_weight,
            context_window=config.common_source_context_window,
        )

    graph = nx.Graph()
    # source_id trên đỉnh: metrics.py gộp bằng chứng cùng nguồn trước khi
    # đếm — thiếu nó thì hai trích dẫn từ một bài bị tính hai nhân chứng.
    graph.add_nodes_from((e.id, {"source_id": e.source_id}) for e in evidence)
    for (a, b), w in gop_trong_so(
        all_edges, cach=config.ket_hop_tin_hieu, he_so=config.he_so_tin_hieu
    ).items():
        graph.add_edge(a, b, weight=w)
    return graph, all_edges


def gop_trong_so(
    edges: list[DependencyEdge],
    *,
    cach: str = "max",
    he_so: Optional[dict[str, float]] = None,
) -> dict[tuple[str, str], float]:
    """Một trọng số cho mỗi cặp bằng chứng từ mọi tín hiệu bắt được cặp đó.

    Trước hết lấy max TRONG từng tín hiệu (một tín hiệu bắn hai lần trên cùng
    cặp không phải hai bằng chứng phụ thuộc), rồi gộp GIỮA các tín hiệu theo
    ``cach``. Cặp không phân biệt thứ tự.
    """
    he_so = he_so or {}
    theo_cap: dict[tuple[str, str], dict[str, float]] = {}
    for e in edges:
        cap = (e.source_a, e.source_b) if e.source_a <= e.source_b else (e.source_b, e.source_a)
        ten = e.signal.value if hasattr(e.signal, "value") else str(e.signal)
        d = theo_cap.setdefault(cap, {})
        d[ten] = max(d.get(ten, 0.0), float(e.weight))
    ra: dict[tuple[str, str], float] = {}
    for cap, theo_tin_hieu in theo_cap.items():
        if cach == "noisy_or":
            con_lai = 1.0
            for ten, w in theo_tin_hieu.items():
                p = min(max(he_so.get(ten, 1.0) * w, 0.0), 1.0)
                con_lai *= 1.0 - p
            ra[cap] = 1.0 - con_lai
        else:
            ra[cap] = max(theo_tin_hieu.values())
    return ra


def extract_clusters(graph: nx.Graph, claim_id: str) -> list[EvidenceCluster]:
    """Thành phần liên thông = nhóm bằng chứng được coi là phụ thuộc lẫn nhau.

    Dùng cho hai việc: (1) chọn nguồn đại diện khi trích dẫn trong báo cáo
    (bước 6), và (2) phân hoạch các cặp khi tính EEC theo
    ``cluster_design_effect`` — design effect áp riêng từng cụm rồi cộng lại
    (xem ``evidence/metrics.py``, PLAN.md §4).

    Cụm KHÔNG gây "đếm hai lần": mỗi cặp (i, j) chỉ thuộc đúng một cụm, nên
    phân hoạch theo cụm dùng mỗi trọng số đúng một lần.
    """
    clusters: list[EvidenceCluster] = []
    for component in nx.connected_components(graph):
        members = sorted(component)
        weights = [
            graph[u][v]["weight"]
            for u, v in combinations(members, 2)
            if graph.has_edge(u, v)
        ]
        clusters.append(
            EvidenceCluster(
                claim_id=claim_id,
                evidence_ids=members,
                representative_evidence_id=members[0] if members else None,
                average_pairwise_weight=sum(weights) / len(weights) if weights else 0.0,
            )
        )
    return clusters
