"""Finite witnesses for distinct-target rewrites with disjoint fresh IDs."""

from collections import Counter
from copy import deepcopy
from itertools import combinations_with_replacement, product

import pytest

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def test_distinct_rewrites_commute_on_small_port_graphs() -> None:
    incidences = list(product(("a", "b", "c"), ("in", "out")))
    edges = [Edge(u, p, v, q) for (u, p), (v, q) in product(incidences, repeat=2)]
    count = 0
    for size in range(3):
        for host_edges in combinations_with_replacement(edges, size):
            for ai, ao, bi, bo in product(("x", "y"), repeat=4):
                host = HybridGraph(
                    nodes={"a": Counter(a=2), "b": Counter(a=2), "c": Counter()},
                    edges=list(host_edges),
                )
                p = Production(
                    "p",
                    Counter(a=1),
                    {"x": Counter(a=1), "y": Counter()},
                    (("x", "out", "y", "in"),),
                    {"in": ai, "out": ao},
                    "x",
                )
                q = Production(
                    "q",
                    Counter(a=1),
                    {"x": Counter(a=1), "y": Counter()},
                    (("x", "out", "y", "in"),),
                    {"in": bi, "out": bo},
                    "x",
                )
                left, right = deepcopy(host), deepcopy(host)
                assert expand_with_tentacles(left, "a", p, prefix="p1")
                assert expand_with_tentacles(left, "b", q, prefix="p2")
                assert expand_with_tentacles(right, "b", q, prefix="p2")
                assert expand_with_tentacles(right, "a", p, prefix="p1")
                assert left.nodes == right.nodes
                assert Counter(left.edges) == Counter(right.edges)
                count += 1
    assert count == 11248


def test_colliding_allocations_make_second_rewrite_fail() -> None:
    host = HybridGraph(nodes={"a": Counter(a=1), "b": Counter(b=1)})
    p = Production("p", Counter(a=1), {"x": Counter(a=1)}, (), {}, "x")
    q = Production("q", Counter(b=1), {"x": Counter(b=1)}, (), {}, "x")
    left, right = deepcopy(host), deepcopy(host)
    expand_with_tentacles(left, "a", p, prefix="same")
    expand_with_tentacles(right, "b", q, prefix="same")
    with pytest.raises(ValueError, match="fresh"):
        expand_with_tentacles(left, "b", q, prefix="same")
    with pytest.raises(ValueError, match="fresh"):
        expand_with_tentacles(right, "a", p, prefix="same")
    assert left.nodes != right.nodes
