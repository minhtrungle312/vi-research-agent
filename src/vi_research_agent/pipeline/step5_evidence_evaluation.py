"""Bước 5 — Đánh giá bằng chứng: tính EEC và IR cho từng Claim.

Xem ``evidence/metrics.py`` cho công thức và ``PLAN.md`` §4 cho cơ sở lý
thuyết. Bước này thuần tính toán trên đồ thị đã dựng ở bước 4, không gọi LLM.
"""
from __future__ import annotations

from typing import Optional

import networkx as nx

from ..evidence.metrics import CLUSTER_DESIGN_EFFECT, compute_evidence_metrics
from ..models.schemas import Claim, EvidenceCluster, EvidenceMetrics


def evaluate_evidence(
    claims: list[Claim],
    graph: nx.Graph,
    clusters_by_claim: dict[str, list[EvidenceCluster]],
    *,
    formula: str = CLUSTER_DESIGN_EFFECT,
    edge_threshold: float = 0.0,
    bo_evidence_ids: Optional[set[str]] = None,
) -> list[EvidenceMetrics]:
    """``formula`` đến từ ``config.evidence_metrics.formula`` (xem
    ``evidence/metrics.py`` cho hai lựa chọn và lý do mặc định).

    ``bo_evidence_ids``: bằng chứng KHÔNG được tính là xác nhận (vd từ nguồn
    mạng xã hội ở chế độ ``search.nguon_mxh: danh_dau``). Nhận định chỉ có
    bằng chứng loại này nhận EEC = 0 (có đo, và không có nguồn uy tín nào) chứ
    không bị bỏ khỏi danh sách chỉ số ("chưa đo được" là chuyện khác)."""
    bo = bo_evidence_ids or set()
    metrics: list[EvidenceMetrics] = []
    for claim in claims:
        if not claim.evidence_ids:
            continue
        ids = [i for i in claim.evidence_ids if i not in bo]
        if not ids:
            metrics.append(EvidenceMetrics(
                claim_id=claim.id, raw_source_count=0, effective_evidence_count=0.0,
                independence_ratio=0.0, formula=formula, so_nguon_goc=0, don_nguon_goc=None,
            ))
            continue
        metrics.append(
            compute_evidence_metrics(
                claim.id,
                ids,
                graph,
                clusters=clusters_by_claim.get(claim.id),
                formula=formula,
                edge_threshold=edge_threshold,
            )
        )
    return metrics
