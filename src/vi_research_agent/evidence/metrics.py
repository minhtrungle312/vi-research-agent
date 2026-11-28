"""Công thức EEC (Effective Evidence Count) và IR (Independence Ratio).

Xem ``PLAN.md`` §4 cho phần diễn giải và cơ sở lý thuyết (Kish 1965 — design
effect; Fitelson 2001, Bovens & Hartmann 2003 — bằng chứng độc lập trong suy
luận Bayes).

Nền tảng chung là *design effect* của Kish (1965): với n quan sát có tương
quan nội cụm ρ, cỡ mẫu hiệu dụng là ``n / (1 + (n - 1) · ρ)``. Ở đây ρ được
thay bằng trọng số phụ thuộc ước lượng từ đồ thị phụ thuộc.

Có hai cách áp công thức đó, khác nhau ở phạm vi lấy trung bình trọng số:

``cluster_design_effect`` (MẶC ĐỊNH — dùng cho kết quả chính)
    Áp design effect RIÊNG cho từng thành phần liên thông, rồi cộng lại::

        EEC = Σ_c  n_c / (1 + (n_c - 1) · w̄_c)

    với n_c là số nguồn trong cụm c và w̄_c là trung bình trọng số trên mọi
    cặp BÊN TRONG cụm c (0 cho cặp không có cạnh). Đây là dạng đúng của
    design effect cho mẫu phân cụm: Kish định nghĩa nó theo tương quan nội
    cụm, nên trung bình phải lấy trong cụm, không phải trên toàn bộ ma trận.

``global_design_effect`` (PHIÊN BẢN CŨ — chỉ giữ để so sánh trong ablation)
    Lấy w̄ trên MỌI cặp của cả tập n nguồn::

        EEC = n / (1 + (n - 1) · w̄)

    Dạng này chỉ trùng với ``cluster_design_effect`` khi các cụm CÓ CÙNG KÍCH
    THƯỚC. Khi kích thước cụm lệch nhau, các cặp độc lập giữa hai cụm bị
    trộn vào cùng một trung bình với các cặp trùng lặp trong cụm, làm EEC
    tụt xuống DƯỚI số cụm độc lập thực tế — xem
    ``tests/test_evidence_metrics.py::test_unequal_clusters_*``. Ví dụ: một
    tin được 10 trang đăng lại + 3 nguồn độc lập (n=13, 4 cụm) cho EEC≈1.64,
    tức là thấp hơn cả 2, dù có 4 bằng chứng độc lập. Đó chính là kịch bản
    trung tâm của đề án (tin tức tiếng Việt bị đăng lại hàng loạt), nên dạng
    cũ không dùng được làm chỉ số chính.

Đơn vị đếm là NGUỒN (gộp bằng chứng theo ``source_id`` trước khi tính), và
dạng theo cụm tách cụm SAU ngưỡng cạnh θ (``edge_threshold``). Kiểm chứng bằng
mô phỏng biết trước đáp án + ba tiên đề: ``scripts/thu_nghiem_cong_thuc_eec.py``,
``docs/DE_CUONG_5_5_2_SUA.md``.

Cả hai dạng đều có chung đặc tính biên:
    mọi nguồn độc lập (không cạnh) → EEC = n, IR = 1
    mọi nguồn hoàn toàn phụ thuộc (một cụm, w̄ = 1) → EEC = 1, IR = 1/n

IR luôn là ``EEC / n`` ∈ (0, 1]. Lưu ý khi báo cáo: IR có sàn 1/n, nên KHÔNG
so sánh trực tiếp IR giữa các Claim có số nguồn n khác nhau; để tổng hợp trên
nhiều Claim dùng ``evaluation/metrics.py::mean_independence_ratio`` (có trọng
số theo n, tương đương ΣEEC / Σn).
"""
from __future__ import annotations

from itertools import combinations
from typing import Optional

import networkx as nx

from ..models.schemas import EvidenceCluster, EvidenceMetrics
from .dependency_graph import extract_clusters

CLUSTER_DESIGN_EFFECT = "cluster_design_effect"
GLOBAL_DESIGN_EFFECT = "global_design_effect"
SUPPORTED_FORMULAS = (CLUSTER_DESIGN_EFFECT, GLOBAL_DESIGN_EFFECT)


def average_pairwise_weight(graph: nx.Graph, evidence_ids: list[str]) -> float:
    """w̄ trên toàn bộ cặp trong ``evidence_ids`` — không chỉ các cặp có cạnh.

    Cặp không có cạnh nào trong đồ thị đóng góp trọng số 0, đúng theo định
    nghĩa "không có tín hiệu phụ thuộc nào giữa hai nguồn này".
    """
    n = len(evidence_ids)
    if n < 2:
        return 0.0
    total = 0.0
    count = 0
    for a, b in combinations(evidence_ids, 2):
        total += graph[a][b]["weight"] if graph.has_edge(a, b) else 0.0
        count += 1
    return total / count


def _design_effect(subgraph: nx.Graph, members: list[str]) -> float:
    """``n / (1 + (n-1)·w̄)`` cho MỘT tập nguồn, với w̄ lấy trong tập đó."""
    n = len(members)
    if n <= 1:
        return float(n)
    w_bar = average_pairwise_weight(subgraph, members)
    return n / (1 + (n - 1) * w_bar)


def _gop_theo_nguon(subgraph: nx.Graph, evidence_ids: list[str]) -> nx.Graph:
    """Đồ thị cấp nguồn: mỗi đỉnh một ``source_id``; trọng số giữa hai nguồn
    là trọng số LỚN NHẤT giữa các cặp bằng chứng của chúng — cùng quy tắc kết
    hợp mà ``build_dependency_graph`` dùng giữa các tín hiệu."""
    nguon_cua = {
        e: subgraph.nodes[e].get("source_id") or e for e in evidence_ids
    }
    g = nx.Graph()
    g.add_nodes_from(dict.fromkeys(nguon_cua[e] for e in evidence_ids))
    for u, v, d in subgraph.edges(data=True):
        a, b = nguon_cua[u], nguon_cua[v]
        if a == b:
            continue
        w = d.get("weight", 0.0)
        if g.has_edge(a, b):
            g[a][b]["weight"] = max(g[a][b]["weight"], w)
        else:
            g.add_edge(a, b, weight=w)
    return g


def compute_evidence_metrics(
    claim_id: str,
    evidence_ids: list[str],
    graph: nx.Graph,
    *,
    clusters: Optional[list[EvidenceCluster]] = None,
    formula: str = CLUSTER_DESIGN_EFFECT,
    edge_threshold: float = 0.0,
) -> EvidenceMetrics:
    """Tính EEC/IR cho một Claim từ đồ thị phụ thuộc đã dựng cho các bằng
    chứng của nó (xem ``dependency_graph.build_dependency_graph``).

    ``clusters`` có thể truyền sẵn (đã tính một lần cho cả pipeline) để tránh
    tính lại; nếu không truyền, hàm tự tính từ subgraph tương ứng.

    ``edge_threshold`` (θ): cạnh có trọng số dưới θ không dùng để tách cụm
    và tính 0 trong trung bình nội cụm. Chỉ áp cho dạng theo cụm; dạng toàn
    cục dùng mọi trọng số, đúng định nghĩa của nó. Mặc định 0.0 giữ hành vi
    cũ cho nơi gọi trực tiếp; pipeline truyền giá trị từ config.

    ``raw_source_count`` là số NGUỒN phân biệt (đọc ``source_id`` gắn trên
    đỉnh bởi ``build_dependency_graph``); đỉnh không mang ``source_id`` được
    coi là một nguồn riêng.

    ``formula`` chọn giữa ``cluster_design_effect`` (mặc định) và
    ``global_design_effect`` (dạng cũ, dùng cho thí nghiệm cắt bỏ). Xem
    docstring của module.

    Raises:
        ValueError: nếu ``formula`` không hợp lệ, hoặc ``evidence_ids`` chứa
            id trùng lặp / id không có trong ``graph``. Trước đây một id sai
            chính tả bị networkx bỏ qua âm thầm và được tính như một nguồn
            độc lập, làm EEC cao hơn thực tế.
    """
    if formula not in SUPPORTED_FORMULAS:
        raise ValueError(
            f"formula không hợp lệ: {formula!r}; chọn một trong {SUPPORTED_FORMULAS}"
        )

    duplicates = {eid for eid in evidence_ids if evidence_ids.count(eid) > 1}
    if duplicates:
        raise ValueError(f"evidence_ids có id trùng lặp: {sorted(duplicates)}")

    missing = [eid for eid in evidence_ids if eid not in graph]
    if missing:
        raise ValueError(
            f"evidence_ids chứa id không có trong đồ thị phụ thuộc: {sorted(missing)}"
        )

    subgraph = graph.subgraph(evidence_ids)
    # Đơn vị đếm là NGUỒN, không phải bằng chứng: một bài cho hai câu trích
    # cùng ủng hộ một nhận định vẫn là MỘT nhân chứng. Trước 26/09/2026 đỉnh
    # là bằng chứng và không tín hiệu nào nối hai bằng chứng cùng source_id,
    # nên trường hợp đó cho EEC = 2, IR = 1 ("độc lập hoàn toàn").
    source_graph = _gop_theo_nguon(subgraph, evidence_ids)
    n = source_graph.number_of_nodes()
    # Đồ thị sau ngưỡng θ: dùng tách cụm cho dạng theo cụm, và đếm cụm
    # nguồn gốc (EEC_cc, cờ đơn nguồn gốc) cho CẢ hai dạng.
    cat = nx.Graph()
    cat.add_nodes_from(source_graph.nodes)
    cat.add_edges_from(
        (u, v, d)
        for u, v, d in source_graph.edges(data=True)
        if d.get("weight", 0.0) >= edge_threshold
    )
    so_nguon_goc = nx.number_connected_components(cat) if n else 0

    if n == 0:
        # Claim không có bằng chứng: IR không xác định. Trả 0.0 (KHÔNG phải
        # 1.0 = "hoàn toàn độc lập") để không làm đẹp giả các số tổng hợp ở
        # evaluation/metrics.py. Bước 5 vốn đã bỏ qua các Claim rỗng.
        eec, ir = 0.0, 0.0
    elif formula == GLOBAL_DESIGN_EFFECT:
        eec = _design_effect(source_graph, list(source_graph.nodes))
        ir = eec / n
    else:
        # Cụm = thành phần liên thông SAU ngưỡng θ. Không ngưỡng thì trọng số
        # mềm (noisy-OR, σ_sem liên tục) nối gần như mọi cặp cùng chủ đề, đồ
        # thị dính thành một khối và dạng theo cụm suy biến ĐÚNG BẰNG dạng
        # toàn cục — xem scripts/thu_nghiem_cong_thuc_eec.py.
        eec = sum(
            _design_effect(cat, sorted(component))
            for component in nx.connected_components(cat)
        )
        ir = eec / n

    if clusters is None:
        clusters = extract_clusters(subgraph, claim_id)

    return EvidenceMetrics(
        claim_id=claim_id,
        raw_source_count=n,
        effective_evidence_count=eec,
        independence_ratio=ir,
        clusters=clusters,
        formula=formula,
        so_nguon_goc=so_nguon_goc if n else None,
        eir_chuan_hoa=(max(0.0, min(1.0, (eec - 1) / (n - 1))) if n >= 2 else None),
        don_nguon_goc=(so_nguon_goc == 1) if n else None,
    )
