from .dependency_graph import build_dependency_graph, extract_clusters
from .metrics import compute_evidence_metrics
from .similarity import cross_lingual_similarity, same_language_similarity

__all__ = [
    "build_dependency_graph",
    "extract_clusters",
    "compute_evidence_metrics",
    "cross_lingual_similarity",
    "same_language_similarity",
]
