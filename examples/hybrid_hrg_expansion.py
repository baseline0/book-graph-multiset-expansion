"""Hybrid HRG-tentacle + multiset-guarded node expansion (Chapter 4 companion)."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Edge:
    """Undirected edge tracking endpoint vertex IDs and boundary port names."""

    u: str
    u_port: str
    v: str
    v_port: str


@dataclass(frozen=True)
class Production:
    """Hybrid expansion rule: multiset guard + inserted subgraph + tentacle attachment map."""

    name: str
    guard: Counter[str]
    inserted_nodes: dict[str, Counter[str]]
    inserted_edges: tuple[tuple[str, str, str, str], ...]
    tentacles: dict[str, str]
    anchor_local_id: str

    def is_conservative(self) -> bool:
        """Return True iff inserted node multisets partition the consumed guard exactly."""
        total: Counter[str] = Counter()
        for ms in self.inserted_nodes.values():
            total += ms
        return total == self.guard


@dataclass
class HybridGraph:
    """Graph with multiset-labelled vertices and port-labelled edges."""

    nodes: dict[str, Counter[str]] = field(default_factory=dict)
    edges: list[Edge] = field(default_factory=list)

    def total_multiset(self) -> Counter[str]:
        total: Counter[str] = Counter()
        for ms in self.nodes.values():
            total += ms
        return total


def expand_with_tentacles(
    graph: HybridGraph,
    node_id: str,
    prod: Production,
    *,
    prefix: str,
) -> dict[str, str]:
    """Fire ``prod`` on ``node_id`` if its multiset satisfies ``prod.guard``.

    Returns mapping from local subgraph IDs to newly created graph vertex IDs,
    or ``{}`` if the guard is not satisfied.
    """
    current = graph.nodes[node_id]
    if not all(current[sym] >= cnt for sym, cnt in prod.guard.items()):
        return {}

    # Validate the complete rewrite before mutating the host. Counter subtraction
    # silently drops nonpositive entries, so labels must be genuine multisets.
    labels = [current, prod.guard, *prod.inserted_nodes.values()]
    if any(not isinstance(n, int) or n < 0 for label in labels for n in label.values()):
        raise ValueError("multiset counts must be nonnegative integers")
    if prod.anchor_local_id not in prod.inserted_nodes:
        raise ValueError("anchor must name an inserted vertex")
    new_ids = {local_id: f"{prefix}_{local_id}" for local_id in prod.inserted_nodes}
    if len(set(new_ids.values())) != len(new_ids) or set(new_ids.values()) & graph.nodes.keys():
        raise ValueError("inserted vertex IDs must be fresh")
    if any(u not in new_ids or v not in new_ids for u, _, v, _ in prod.inserted_edges):
        raise ValueError("inserted edge must reference inserted vertices")
    for edge in graph.edges:
        for vertex, port in ((edge.u, edge.u_port), (edge.v, edge.v_port)):
            if vertex == node_id and prod.tentacles.get(port) not in new_ids:
                raise ValueError(f"missing or invalid tentacle for port {port!r}")

    remainder = current - prod.guard
    del graph.nodes[node_id]

    id_map: dict[str, str] = {}
    for local_id, local_ms in sorted(prod.inserted_nodes.items()):
        new_id = f"{prefix}_{local_id}"
        id_map[local_id] = new_id
        ms = Counter(local_ms)
        if local_id == prod.anchor_local_id:
            ms += remainder
        graph.nodes[new_id] = ms

    reconnected: list[Edge] = []
    for edge in graph.edges:
        u, up, v, vp = edge.u, edge.u_port, edge.v, edge.v_port
        if u == node_id:
            u = id_map[prod.tentacles[up]]
        if v == node_id:
            v = id_map[prod.tentacles[vp]]
        reconnected.append(Edge(u=u, u_port=up, v=v, v_port=vp))

    for lu, lup, lv, lvp in prod.inserted_edges:
        reconnected.append(Edge(u=id_map[lu], u_port=lup, v=id_map[lv], v_port=lvp))

    graph.edges = reconnected
    return id_map


if __name__ == "__main__":
    g = HybridGraph(
        nodes={"u_in": Counter(), "v0": Counter({"a": 2, "b": 1, "c": 1}), "u_out": Counter()},
        edges=[Edge("u_in", "out", "v0", "in"), Edge("v0", "out", "u_out", "in")],
    )
    rule = Production(
        name="bridge_ab",
        guard=Counter({"a": 1, "b": 1}),
        inserted_nodes={"x": Counter({"a": 1}), "y": Counter({"b": 1})},
        inserted_edges=(("x", "bridge_r", "y", "bridge_l"),),
        tentacles={"in": "x", "out": "y"},
        anchor_local_id="x",
    )
    mapping = expand_with_tentacles(g, "v0", rule, prefix="s1")
    print("mapping:", mapping)
    print("conservative:", rule.is_conservative(), "total:", dict(g.total_multiset()))
    print("edges:", g.edges)
