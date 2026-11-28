"""Bước 4 — Gộp bằng chứng: dựng đồ thị phụ thuộc theo từng Claim.

Bằng chứng chỉ được so sánh trong phạm vi CÙNG một Claim — hai bằng chứng
của hai nhận định khác nhau không có ý nghĩa "phụ thuộc lẫn nhau" theo định
nghĩa ở mục 5.4 proposal, dù có thể đến từ cùng một Source.
"""
from __future__ import annotations

from collections import defaultdict

import networkx as nx

from ..config import EvidenceMergingConfig
from ..evidence.dependency_graph import build_dependency_graph, extract_clusters
from ..models.schemas import Claim, DependencyEdge, EvidenceCluster, ExtractedEvidence, Source


def merge_evidence(
    claims: list[Claim],
    evidence: list[ExtractedEvidence],
    sources: list[Source],
    config: EvidenceMergingConfig,
) -> tuple[nx.Graph, list[DependencyEdge], dict[str, list[EvidenceCluster]]]:
    """Trả về (đồ thị gộp của mọi Claim, mọi cạnh phát hiện được, cụm theo Claim).

    Node id của ``ExtractedEvidence`` là UUID toàn cục nên hợp các subgraph
    theo từng Claim bằng ``nx.union`` an toàn (không trùng tên node).
    """
    evidence_by_claim: dict[str, list[ExtractedEvidence]] = defaultdict(list)
    for e in evidence:
        evidence_by_claim[e.claim_id].append(e)

    combined_graph = nx.Graph()
    all_edges: list[DependencyEdge] = []
    clusters_by_claim: dict[str, list[EvidenceCluster]] = {}

    for claim in claims:
        claim_evidence = evidence_by_claim.get(claim.id, [])
        if not claim_evidence:
            continue
        graph, edges = build_dependency_graph(claim_evidence, sources, config)
        combined_graph = nx.union(combined_graph, graph)
        all_edges.extend(edges)
        clusters_by_claim[claim.id] = extract_clusters(graph, claim.id)

    return combined_graph, all_edges, clusters_by_claim
