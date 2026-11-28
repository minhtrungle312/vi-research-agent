"""Kiểm thử công thức EEC/IR (PLAN.md §4) trên các trường hợp biên và điển hình."""
import itertools

import networkx as nx
import pytest

from vi_research_agent.evidence.metrics import average_pairwise_weight, compute_evidence_metrics


def _graph_from_weights(nodes, weighted_pairs):
    g = nx.Graph()
    g.add_nodes_from(nodes)
    for a, b, w in weighted_pairs:
        g.add_edge(a, b, weight=w)
    return g


def test_single_source_is_fully_independent():
    graph = _graph_from_weights(["a"], [])
    metrics = compute_evidence_metrics("claim-1", ["a"], graph)
    assert metrics.raw_source_count == 1
    assert metrics.effective_evidence_count == 1.0
    assert metrics.independence_ratio == 1.0


def test_fully_independent_sources_eec_equals_n():
    # Không có cạnh nào => w̄ = 0 => EEC = n, IR = 1.
    nodes = ["a", "b", "c", "d"]
    graph = _graph_from_weights(nodes, [])
    metrics = compute_evidence_metrics("claim-1", nodes, graph)
    assert metrics.effective_evidence_count == pytest.approx(4.0)
    assert metrics.independence_ratio == pytest.approx(1.0)


def test_fully_dependent_sources_eec_equals_one():
    # Mọi cặp có trọng số 1 (hoàn toàn phụ thuộc) => w̄ = 1 => EEC = 1.
    nodes = ["a", "b", "c"]
    graph = _graph_from_weights(
        nodes, [("a", "b", 1.0), ("a", "c", 1.0), ("b", "c", 1.0)]
    )
    metrics = compute_evidence_metrics("claim-1", nodes, graph)
    assert metrics.effective_evidence_count == pytest.approx(1.0)
    assert metrics.independence_ratio == pytest.approx(1.0 / 3.0)


def test_two_independent_duplicate_pairs_eec_equals_two():
    # {a,b} trùng lặp hoàn toàn, {c,d} trùng lặp hoàn toàn, hai cụm độc lập
    # với nhau => kỳ vọng trực giác: EEC ~ 2 (mỗi cụm đóng góp 1 bằng chứng).
    nodes = ["a", "b", "c", "d"]
    graph = _graph_from_weights(nodes, [("a", "b", 1.0), ("c", "d", 1.0)])
    metrics = compute_evidence_metrics("claim-1", nodes, graph)
    assert metrics.effective_evidence_count == pytest.approx(2.0)
    assert metrics.independence_ratio == pytest.approx(0.5)


def test_average_pairwise_weight_counts_missing_edges_as_zero():
    nodes = ["a", "b", "c"]
    graph = _graph_from_weights(nodes, [("a", "b", 0.9)])
    # 3 cặp tổng cộng: (a,b)=0.9, (a,c)=0, (b,c)=0 => trung bình = 0.3
    assert average_pairwise_weight(graph, nodes) == pytest.approx(0.3)


def _clustered_graph(sizes, weight=1.0):
    """Đồ thị gồm ``len(sizes)`` cụm rời nhau, cụm thứ i có ``sizes[i]`` nguồn
    liên thông đầy đủ với trọng số ``weight``. Số bằng chứng độc lập đúng =
    ``len(sizes)`` khi weight = 1.0."""
    g = nx.Graph()
    ids = []
    k = 0
    for size in sizes:
        group = [f"n{k + i}" for i in range(size)]
        k += size
        ids += group
        g.add_nodes_from(group)
        for a, b in itertools.combinations(group, 2):
            g.add_edge(a, b, weight=weight)
    return ids, g


@pytest.mark.parametrize(
    "sizes",
    [(2, 1), (3, 1), (5, 1), (3, 2), (8, 1), (3, 1, 1), (10, 1, 1, 1), (6, 3, 1)],
)
def test_unequal_clusters_eec_equals_number_of_clusters(sizes):
    """Với trọng số nhị phân, EEC PHẢI bằng đúng số cụm độc lập — kể cả khi
    các cụm lệch kích thước.

    Đây là ca mà ``global_design_effect`` sai: nó trộn cặp độc lập giữa các
    cụm vào cùng một trung bình với cặp trùng lặp trong cụm.
    """
    ids, graph = _clustered_graph(sizes)
    metrics = compute_evidence_metrics("c", ids, graph)
    assert metrics.effective_evidence_count == pytest.approx(len(sizes))
    assert metrics.independence_ratio == pytest.approx(len(sizes) / len(ids))


def test_unequal_clusters_expose_global_formula_underestimate():
    """Ghim lại hành vi sai của dạng cũ để đối chiếu trong ablation (mục 5.4):
    1 tin được 10 trang đăng lại + 3 nguồn độc lập = 4 bằng chứng độc lập,
    nhưng global_design_effect cho < 2."""
    ids, graph = _clustered_graph((10, 1, 1, 1))
    legacy = compute_evidence_metrics("c", ids, graph, formula="global_design_effect")
    assert legacy.effective_evidence_count < 2.0
    assert legacy.effective_evidence_count < len(ids) * 0.2


def test_adding_a_redundant_copy_never_lowers_eec():
    """Thêm một bản sao y hệt của nguồn đã có không được LÀM GIẢM số bằng
    chứng hiệu dụng — nó chỉ là dư thừa, không phá bằng chứng đang có."""
    before = compute_evidence_metrics("c", ["a", "b"], _graph_from_weights(["a", "b"], []))
    after = compute_evidence_metrics(
        "c",
        ["a", "a_copy", "b"],
        _graph_from_weights(["a", "a_copy", "b"], [("a", "a_copy", 1.0)]),
    )
    assert after.effective_evidence_count >= before.effective_evidence_count
    assert after.effective_evidence_count == pytest.approx(2.0)


def test_equal_sized_clusters_agree_between_formulas():
    """Hai công thức trùng nhau khi các cụm cùng kích thước — đúng như phân
    tích ở docstring module; các test cũ chỉ phủ đúng trường hợp này."""
    for sizes in [(2, 2), (3, 3), (2, 2, 2), (1, 1, 1)]:
        ids, graph = _clustered_graph(sizes)
        a = compute_evidence_metrics("c", ids, graph)
        b = compute_evidence_metrics("c", ids, graph, formula="global_design_effect")
        assert a.effective_evidence_count == pytest.approx(b.effective_evidence_count)


def test_partial_dependency_lies_between_bounds():
    """Trọng số trong khoảng (0,1): EEC phải nằm giữa 'một cụm' và 'độc lập'."""
    ids, graph = _clustered_graph((3, 2), weight=0.5)
    metrics = compute_evidence_metrics("c", ids, graph)
    assert 2.0 < metrics.effective_evidence_count < 5.0


def test_rejects_evidence_id_missing_from_graph():
    graph = _graph_from_weights(["a", "b"], [("a", "b", 1.0)])
    with pytest.raises(ValueError, match="không có trong đồ thị"):
        compute_evidence_metrics("c", ["a", "b", "typo"], graph)


def test_rejects_duplicate_evidence_ids():
    graph = _graph_from_weights(["a", "b"], [])
    with pytest.raises(ValueError, match="trùng lặp"):
        compute_evidence_metrics("c", ["a", "b", "a"], graph)


def test_rejects_unknown_formula():
    graph = _graph_from_weights(["a"], [])
    with pytest.raises(ValueError, match="formula không hợp lệ"):
        compute_evidence_metrics("c", ["a"], graph, formula="nope")


def test_empty_evidence_is_not_reported_as_independent():
    """n=0 phải cho IR=0, không phải 1.0 ('hoàn toàn độc lập') — nếu không sẽ
    làm đẹp giả IR trung bình ở evaluation/metrics.py."""
    metrics = compute_evidence_metrics("c", [], nx.Graph())
    assert metrics.effective_evidence_count == 0.0
    assert metrics.independence_ratio == 0.0


def test_formula_is_recorded_in_output():
    ids, graph = _clustered_graph((2, 1))
    assert compute_evidence_metrics("c", ids, graph).formula == "cluster_design_effect"
    assert (
        compute_evidence_metrics(
            "c", ids, graph, formula="global_design_effect"
        ).formula
        == "global_design_effect"
    )


def test_metrics_are_monotonic_in_dependency_weight():
    nodes = ["a", "b", "c"]
    low_dep = compute_evidence_metrics(
        "c1", nodes, _graph_from_weights(nodes, [("a", "b", 0.2)])
    )
    high_dep = compute_evidence_metrics(
        "c1", nodes, _graph_from_weights(nodes, [("a", "b", 0.9)])
    )
    assert high_dep.effective_evidence_count < low_dep.effective_evidence_count
    assert high_dep.independence_ratio < low_dep.independence_ratio



# --- Đơn vị đếm là NGUỒN, ngưỡng cạnh θ, và ba tiên đề (26/09/2026) ---------

import numpy as _np
import pytest as _pytest

from vi_research_agent.config import load_config as _load_config
from vi_research_agent.evidence.dependency_graph import build_dependency_graph as _build
from vi_research_agent.evidence.metrics import (
    CLUSTER_DESIGN_EFFECT as _CL,
    GLOBAL_DESIGN_EFFECT as _GL,
    compute_evidence_metrics as _eec,
)
from vi_research_agent.models.schemas import (
    ExtractedEvidence as _Ev,
    Source as _Src,
    SourceLanguage as _Lang,
)


def _vec(seed):
    v = _np.random.default_rng(seed).normal(size=16)
    return (v / _np.linalg.norm(v)).tolist()


def test_hai_trich_dan_cung_mot_bai_la_mot_nhan_chung():
    """Lỗi cũ: đỉnh là bằng chứng, không tín hiệu nào nối hai bằng chứng cùng
    source_id → một bài, hai câu trích khác nhau cho EEC = 2, IR = 1."""
    s = _Src(id="s1", url="https://a.vn/1", raw_text="x", language=_Lang.VI)
    ev = [
        _Ev(id="e1", source_id="s1", claim_id="c", quote="Xuất khẩu thép sang EU giảm 8,18% trong quý đầu năm.", embedding=_vec(1)),
        _Ev(id="e2", source_id="s1", claim_id="c", quote="Nguyên nhân chính là cơ chế điều chỉnh biên giới carbon.", embedding=_vec(2)),
    ]
    g, _ = _build(ev, [s], _load_config().evidence_merging)
    for f in (_CL, _GL):
        m = _eec("c", ["e1", "e2"], g, formula=f)
        assert m.raw_source_count == 1
        assert m.effective_evidence_count == _pytest.approx(1.0)


def test_nguon_nhieu_trich_dan_van_noi_duoc_voi_nguon_khac():
    """Gộp theo nguồn không được làm mất cạnh: cạnh giữa HAI bằng chứng bất
    kỳ của hai nguồn là cạnh giữa hai nguồn (lấy trọng số lớn nhất)."""
    g = nx.Graph()
    g.add_nodes_from([("a1", {"source_id": "A"}), ("a2", {"source_id": "A"}), ("b1", {"source_id": "B"})])
    g.add_edge("a2", "b1", weight=1.0)
    m = _eec("c", ["a1", "a2", "b1"], g)
    assert m.raw_source_count == 2
    assert m.effective_evidence_count == _pytest.approx(1.0)


def _khoi(kich_thuoc, w=1.0):
    g = nx.Graph()
    ids, i = [], 0
    for kt in kich_thuoc:
        cum = [f"n{i + k}" for k in range(kt)]
        g.add_nodes_from(cum)
        g.add_edges_from((a, b, {"weight": w}) for j, a in enumerate(cum) for b in cum[j + 1:])
        ids += cum
        i += kt
    return g, ids


def test_tien_de_them_nguon_doc_lap_tang_dung_mot():
    g0, i0 = _khoi([10, 1, 1, 1])
    g1, i1 = _khoi([10, 1, 1, 1, 1])
    e0 = _eec("c", i0, g0).effective_evidence_count
    e1 = _eec("c", i1, g1).effective_evidence_count
    assert e0 == _pytest.approx(4.0)
    assert e1 - e0 == _pytest.approx(1.0)
    # Dạng toàn cục vi phạm tiên đề này — lý do nó không là định nghĩa chính.
    g0g = _eec("c", i0, g0, formula=_GL).effective_evidence_count
    g1g = _eec("c", i1, g1, formula=_GL).effective_evidence_count
    assert g1g - g0g < 0.5


def test_tien_de_them_ban_dang_lai_khong_tang():
    g0, i0 = _khoi([10, 1, 1, 1])
    g1, i1 = _khoi([11, 1, 1, 1])
    assert _eec("c", i1, g1).effective_evidence_count == _pytest.approx(
        _eec("c", i0, g0).effective_evidence_count
    )


def test_trong_so_mem_khong_nguong_suy_bien_ve_dang_toan_cuc():
    """Nền mềm 0,2 giữa mọi cặp khác cụm: không θ thì đồ thị dính một khối và
    dạng theo cụm bằng ĐÚNG dạng toàn cục; θ = 0,5 tách lại được 4 cụm."""
    g, ids = _khoi([10, 1, 1, 1])
    cum = {n: (0 if int(n[1:]) < 10 else int(n[1:])) for n in ids}
    for j, a in enumerate(ids):
        for b in ids[j + 1:]:
            if cum[a] != cum[b]:
                g.add_edge(a, b, weight=0.2)
    khong_nguong = _eec("c", ids, g, edge_threshold=0.0).effective_evidence_count
    toan_cuc = _eec("c", ids, g, formula=_GL).effective_evidence_count
    assert khong_nguong == _pytest.approx(toan_cuc)
    assert _eec("c", ids, g, edge_threshold=0.5).effective_evidence_count == _pytest.approx(4.0)


def test_nguong_khong_anh_huong_dang_toan_cuc():
    g, ids = _khoi([3, 1])
    g.add_edge(ids[0], ids[3], weight=0.2)
    a = _eec("c", ids, g, formula=_GL, edge_threshold=0.0).effective_evidence_count
    b = _eec("c", ids, g, formula=_GL, edge_threshold=0.9).effective_evidence_count
    assert a == _pytest.approx(b)



def test_co_don_nguon_goc_va_eir_chuan_hoa():
    g, ids = _khoi([3])                       # ba nguồn, một gốc
    m = _eec("c", ids, g)
    assert m.so_nguon_goc == 1 and m.don_nguon_goc is True
    assert m.eir_chuan_hoa == _pytest.approx(0.0)

    g, ids = _khoi([1, 1, 1])                 # ba nguồn độc lập
    m = _eec("c", ids, g)
    assert m.so_nguon_goc == 3 and m.don_nguon_goc is False
    assert m.eir_chuan_hoa == _pytest.approx(1.0)

    g, ids = _khoi([1])                       # một nguồn: EIR* không xác định
    m = _eec("c", ids, g)
    assert m.eir_chuan_hoa is None and m.don_nguon_goc is True


def test_adding_duplicate_linked_to_whole_cluster_does_not_raise_eec():
    """Tiên đề 3 (mục 4.4): thêm bản đăng lại nối với MỌI nguồn trong cụm không làm EEC tăng."""
    graph = nx.Graph()
    ids = ["e1", "e2", "e3"]
    graph.add_nodes_from(ids)
    for a, b in itertools.combinations(ids, 2):
        graph.add_edge(a, b, weight=1.0)
    truoc = compute_evidence_metrics("c", ids, graph, edge_threshold=0.5)

    graph.add_node("e4")
    for a in ids:
        graph.add_edge(a, "e4", weight=1.0)
    sau = compute_evidence_metrics("c", ids + ["e4"], graph, edge_threshold=0.5)

    assert sau.effective_evidence_count <= truoc.effective_evidence_count + 1e-9
    assert sau.effective_evidence_count == pytest.approx(1.0)


def test_sparse_cluster_inflates_eec_known_limitation():
    """Giới hạn đã biết (mục 4.4 và 7.2): cụm hình sao cho EEC = n^2/(3n-2), không phải 1."""
    for n in (3, 5, 10):
        graph = nx.Graph()
        ids = [f"e{i}" for i in range(n)]
        graph.add_nodes_from(ids)
        for i in range(1, n):
            graph.add_edge("e0", f"e{i}", weight=1.0)
        m = compute_evidence_metrics("c", ids, graph, edge_threshold=0.5)
        assert m.effective_evidence_count == pytest.approx(n * n / (3 * n - 2))
