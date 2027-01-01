"""Minimal runnable example of multiset-driven node expansion."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field


@dataclass
class MultisetGraph:
    """Undirected graph whose nodes carry Counter multisets."""

    nodes: dict[str, Counter[str]] = field(default_factory=dict)
    edges: set[tuple[str, str]] = field(default_factory=set)

    def add_edge(self, u: str, v: str) -> None:
        a, b = sorted((u, v))
        self.edges.add((a, b))


def expand_node(graph: MultisetGraph, node_id: str, trigger: Counter[str], *, prefix: str) -> list[str]:
    """Expand ``node_id`` if its multiset contains ``trigger``, inserting a path subgraph."""
    current = graph.nodes[node_id]
    if not all(current[k] >= count for k, count in trigger.items()):
        return []

    remainder = current - trigger
    new_ids: list[str] = []
    for idx, (symbol, count) in enumerate(sorted(trigger.items())):
        child_id = f"{prefix}_{idx}_{symbol}"
        graph.nodes[child_id] = Counter({symbol: count})
        new_ids.append(child_id)

    graph.nodes[node_id] = remainder
    prev = node_id
    for child_id in new_ids:
        graph.add_edge(prev, child_id)
        prev = child_id
    return new_ids


if __name__ == "__main__":
    g = MultisetGraph(nodes={"root": Counter({"a": 2, "b": 1, "c": 1})})
    inserted = expand_node(g, "root", Counter({"a": 1, "b": 1}), prefix="step1")
    print("inserted:", inserted)
    print("nodes:", {k: dict(v) for k, v in g.nodes.items()})
    print("edges:", sorted(g.edges))
