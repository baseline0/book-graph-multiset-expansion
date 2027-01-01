"""Verification tests for examples/minimal_expansion.py."""

from __future__ import annotations

from collections import Counter

from examples.minimal_expansion import MultisetGraph, expand_node


def test_expand_node_conserves_multiset_and_inserts_subgraph() -> None:
    graph = MultisetGraph(nodes={"root": Counter({"a": 2, "b": 1, "c": 1})})
    inserted = expand_node(graph, "root", Counter({"a": 1, "b": 1}), prefix="s1")

    assert inserted == ["s1_0_a", "s1_1_b"]
    assert graph.nodes["root"] == Counter({"a": 1, "c": 1})
    assert graph.nodes["s1_0_a"] == Counter({"a": 1})
    assert graph.nodes["s1_1_b"] == Counter({"b": 1})
    assert sorted(graph.edges) == [("root", "s1_0_a"), ("s1_0_a", "s1_1_b")]


def test_expand_node_does_nothing_when_trigger_not_contained() -> None:
    graph = MultisetGraph(nodes={"root": Counter({"a": 1})})
    inserted = expand_node(graph, "root", Counter({"a": 2}), prefix="s1")

    assert inserted == []
    assert graph.nodes == {"root": Counter({"a": 1})}
    assert graph.edges == set()
