"""Verification tests for Chapter 4 hybrid HRG + multiset-guarded expansion."""

from __future__ import annotations

from collections import Counter

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def _bridge_rule() -> Production:
    return Production(
        name="bridge_ab",
        guard=Counter({"a": 1, "b": 1}),
        inserted_nodes={"x": Counter({"a": 1}), "y": Counter({"b": 1})},
        inserted_edges=(("x", "bridge_r", "y", "bridge_l"),),
        tentacles={"in": "x", "out": "y"},
        anchor_local_id="x",
    )


def test_hybrid_expansion_reconnects_tentacles_and_conserves_multiset() -> None:
    graph = HybridGraph(
        nodes={"u_in": Counter(), "v0": Counter({"a": 2, "b": 1, "c": 1}), "u_out": Counter()},
        edges=[Edge("u_in", "out", "v0", "in"), Edge("v0", "out", "u_out", "in")],
    )
    rule = _bridge_rule()
    assert rule.is_conservative()
    before_total = graph.total_multiset()

    mapping = expand_with_tentacles(graph, "v0", rule, prefix="s1")

    assert mapping == {"x": "s1_x", "y": "s1_y"}
    assert "v0" not in graph.nodes
    assert graph.nodes["s1_x"] == Counter({"a": 2, "c": 1})
    assert graph.nodes["s1_y"] == Counter({"b": 1})
    assert graph.total_multiset() == before_total
    assert graph.edges == [
        Edge("u_in", "out", "s1_x", "in"),
        Edge("s1_y", "out", "u_out", "in"),
        Edge("s1_x", "bridge_r", "s1_y", "bridge_l"),
    ]


def test_disjoint_vertex_expansions_commute() -> None:
    rule = _bridge_rule()
    g1 = HybridGraph(nodes={"v1": Counter({"a": 1, "b": 1}), "v2": Counter({"a": 1, "b": 1})})
    g2 = HybridGraph(nodes={"v1": Counter({"a": 1, "b": 1}), "v2": Counter({"a": 1, "b": 1})})

    expand_with_tentacles(g1, "v1", rule, prefix="p1")
    expand_with_tentacles(g1, "v2", rule, prefix="p2")

    expand_with_tentacles(g2, "v2", rule, prefix="p2")
    expand_with_tentacles(g2, "v1", rule, prefix="p1")

    assert g1.nodes == g2.nodes
    assert sorted((e.u, e.v) for e in g1.edges) == sorted((e.u, e.v) for e in g2.edges)
