"""Finite witnesses for guarded label accounting and its implementation boundary."""

import json
from collections import Counter
from itertools import product
from pathlib import Path

import pytest

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def test_guarded_accounting_exhaustive_small_domain() -> None:
    # All two-symbol target, guard and allocation multiplicities in 0..2.
    vectors = list(product(range(3), repeat=2))
    for target, guard, allocation in product(vectors, repeat=3):
        if any(g > t for t, g in zip(target, guard)):
            continue
        graph = HybridGraph(nodes={"v": Counter(dict(zip("ab", target))), "other": Counter(c=2)})
        rule = Production(
            name="finite",
            guard=Counter(dict(zip("ab", guard))),
            inserted_nodes={"x": Counter(dict(zip("ab", allocation))), "y": Counter()},
            inserted_edges=(("x", "r", "y", "l"),),
            tentacles={"in": "x", "out": "y"},
            anchor_local_id="x",
        )
        before = graph.total_multiset()
        expand_with_tentacles(graph, "v", rule, prefix="fresh")
        expected = Counter(c=2)
        expected.update({s: t - g + a for s, t, g, a in zip("ab", target, guard, allocation)})
        assert graph.total_multiset() == expected
        after = graph.total_multiset()
        if allocation == guard:
            assert after == before
        if all(a <= g for a, g in zip(allocation, guard)):
            assert after <= before
        if all(g <= a for a, g in zip(allocation, guard)):
            assert before <= after


def test_self_loop_rewires_both_endpoints_and_preserves_residual() -> None:
    graph = HybridGraph(nodes={"v": Counter(a=3)}, edges=[Edge("v", "in", "v", "out")])
    rule = Production("split", Counter(a=1), {"x": Counter(a=1), "y": Counter()}, (), {"in": "x", "out": "y"}, "x")
    expand_with_tentacles(graph, "v", rule, prefix="fresh")
    assert graph.nodes == {"fresh_x": Counter(a=3), "fresh_y": Counter()}
    assert graph.edges == [Edge("fresh_x", "in", "fresh_y", "out")]


def test_unsatisfied_guard_does_not_mutate() -> None:
    graph = HybridGraph(nodes={"v": Counter(a=1)})
    rule = Production("blocked", Counter(a=2), {"x": Counter(a=2)}, (), {}, "x")
    assert expand_with_tentacles(graph, "v", rule, prefix="fresh") == {}
    assert graph.nodes == {"v": Counter(a=1)}


def test_collision_is_rejected_without_mutation() -> None:
    graph = HybridGraph(nodes={"v": Counter(a=1), "p_x": Counter(b=2)})
    rule = Production("split", Counter(a=1), {"x": Counter(a=1)}, (), {}, "x")
    with pytest.raises(ValueError, match="fresh"):
        expand_with_tentacles(graph, "v", rule, prefix="p")
    assert graph.nodes == {"v": Counter(a=1), "p_x": Counter(b=2)}


def test_missing_anchor_is_rejected_without_mutation() -> None:
    graph = HybridGraph(nodes={"v": Counter(a=2)})
    rule = Production("split", Counter(a=1), {"x": Counter(a=1)}, (), {}, "missing")
    with pytest.raises(ValueError, match="anchor"):
        expand_with_tentacles(graph, "v", rule, prefix="p")
    assert graph.nodes == {"v": Counter(a=2)}


def test_unmapped_port_is_rejected_without_mutation() -> None:
    edge = Edge("v", "missing", "v", "in")
    graph = HybridGraph(nodes={"v": Counter(a=2)}, edges=[edge])
    rule = Production("split", Counter(a=1), {"x": Counter(a=1)}, (), {"in": "x"}, "x")
    with pytest.raises(ValueError, match="tentacle"):
        expand_with_tentacles(graph, "v", rule, prefix="p")
    assert graph.nodes == {"v": Counter(a=2)}
    assert graph.edges == [edge]


def test_guarded_theorem_receipt_matches_source() -> None:
    from scripts.book_trace import validate_receipt

    root = Path(__file__).resolve().parents[2]
    receipt = json.loads((root / "trace/receipts/guarded-conservation.json").read_text())
    source = (root / "lean/BookProofs/GuardedConservation.lean").read_text()
    validate_receipt(receipt, source, "BookProofs.GuardedConservation", "BookProofs.guarded_preserves_total")
