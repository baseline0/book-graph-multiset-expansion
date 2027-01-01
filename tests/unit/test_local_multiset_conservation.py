"""Verification tests for Chapter 3: Local Multiset Conservation (Lemma 3.1)."""

from __future__ import annotations

from collections import Counter

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def test_local_allocation_implies_global_multiset_conservation() -> None:
    """Construct a small expansion where H partitions M and verify L(G') == L(G)."""
    # Graph G: u -- v -- w, with target vertex v carrying exact rule LHS M = {a^2, b, c}
    graph = HybridGraph(
        nodes={
            "u": Counter({"x": 1}),
            "v": Counter({"a": 2, "b": 1, "c": 1}),
            "w": Counter({"y": 2}),
        },
        edges=[Edge("u", "out", "v", "in"), Edge("v", "out", "w", "in")],
    )

    # Rule r whose inserted vertices {h1, h2, h3} partition M = {a^2, b, c}
    rule = Production(
        name="partition_triad",
        guard=Counter({"a": 2, "b": 1, "c": 1}),
        inserted_nodes={
            "h1": Counter({"a": 1}),
            "h2": Counter({"a": 1, "b": 1}),
            "h3": Counter({"c": 1}),
        },
        inserted_edges=(
            ("h1", "p2", "h2", "p1"),
            ("h2", "p2", "h3", "p1"),
        ),
        tentacles={"in": "h1", "out": "h3"},
        anchor_local_id="h1",
    )

    # Local condition: sum_{w in V(H)} l(w) == M
    assert rule.is_conservative()
    local_sum = sum(rule.inserted_nodes.values(), Counter())
    assert local_sum == graph.nodes["v"]

    before_total = graph.total_multiset()
    mapping = expand_with_tentacles(graph, "v", rule, prefix="step1")

    assert len(mapping) == 3
    assert "v" not in graph.nodes
    # Global consequence: L(G') == L(G)
    assert graph.total_multiset() == before_total
    assert graph.total_multiset() == Counter({"a": 2, "b": 1, "c": 1, "x": 1, "y": 2})


def test_non_conservative_rule_fails_local_check_and_breaks_conservation() -> None:
    """Confirm that duplicating a label violates is_conservative() and changes L(G)."""
    graph = HybridGraph(nodes={"v": Counter({"a": 1, "b": 1})})
    duplicating_rule = Production(
        name="duplicate_a",
        guard=Counter({"a": 1, "b": 1}),
        inserted_nodes={"h1": Counter({"a": 2}), "h2": Counter({"b": 1})},
        inserted_edges=(("h1", "r", "h2", "l"),),
        tentacles={},
        anchor_local_id="h1",
    )

    assert not duplicating_rule.is_conservative()
    before_total = graph.total_multiset()
    expand_with_tentacles(graph, "v", duplicating_rule, prefix="dup")
    assert graph.total_multiset() != before_total


def test_contractive_regime_decreases_total_multiset() -> None:
    """Contractive rule (sum l(w) < M) yields L(G') <= L(G) pointwise."""
    graph = HybridGraph(
        nodes={"u": Counter({"x": 1}), "v": Counter({"a": 2, "b": 1})},
        edges=[Edge("u", "out", "v", "in")],
    )
    contractive_rule = Production(
        name="reduce_a",
        guard=Counter({"a": 2, "b": 1}),
        inserted_nodes={"h1": Counter({"a": 1}), "h2": Counter({"b": 1})},
        inserted_edges=(("h1", "r", "h2", "l"),),
        tentacles={"in": "h1"},
        anchor_local_id="h1",
    )

    local_sum = sum(contractive_rule.inserted_nodes.values(), Counter())
    assert local_sum < contractive_rule.guard

    before_total = graph.total_multiset()
    expand_with_tentacles(graph, "v", contractive_rule, prefix="c1")
    after_total = graph.total_multiset()

    assert after_total < before_total
    assert after_total == Counter({"a": 1, "b": 1, "x": 1})


def test_expansive_regime_increases_total_multiset() -> None:
    """Expansive rule (M < sum l(w)) yields L(G) <= L(G') pointwise."""
    graph = HybridGraph(
        nodes={"u": Counter({"x": 1}), "v": Counter({"a": 1, "b": 1})},
        edges=[Edge("u", "out", "v", "in")],
    )
    expansive_rule = Production(
        name="amplify_ab",
        guard=Counter({"a": 1, "b": 1}),
        inserted_nodes={"h1": Counter({"a": 2}), "h2": Counter({"b": 1, "c": 1})},
        inserted_edges=(("h1", "r", "h2", "l"),),
        tentacles={"in": "h1"},
        anchor_local_id="h1",
    )

    local_sum = sum(expansive_rule.inserted_nodes.values(), Counter())
    assert expansive_rule.guard < local_sum

    before_total = graph.total_multiset()
    expand_with_tentacles(graph, "v", expansive_rule, prefix="e1")
    after_total = graph.total_multiset()

    assert before_total < after_total
    assert after_total == Counter({"a": 2, "b": 1, "c": 1, "x": 1})
