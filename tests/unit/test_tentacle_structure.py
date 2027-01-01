"""Finite structural witnesses for the port-rewiring specification."""

import json
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def connected(graph: HybridGraph) -> bool:
    """Connectivity of the undirected projection; the empty graph is not connected."""
    if not graph.nodes:
        return False
    seen = {next(iter(graph.nodes))}
    while True:
        expanded = seen | {v for e in graph.edges for u, v in ((e.u, e.v), (e.v, e.u)) if u in seen}
        if expanded == seen:
            return len(seen) == len(graph.nodes)
        seen = expanded


def test_exhaustive_small_port_rewiring() -> None:
    # Indexed edges may repeat, so this includes loops and parallel edges.
    incidences = list(product(("l", "v", "r"), ("in", "out")))
    candidates = [Edge(u, p, v, q) for (u, p), (v, q) in product(incidences, repeat=2)]
    for size in range(3):
        for edges in combinations_with_replacement(candidates, size):
            for in_dest, out_dest in product(("x", "y"), repeat=2):
                graph = HybridGraph(nodes={n: Counter() for n in ("l", "v", "r")}, edges=list(edges))
                original_connected = connected(graph)
                mapping = {"in": in_dest, "out": out_dest}
                rule = Production(
                    "bridge",
                    Counter(),
                    {"x": Counter(), "y": Counter()},
                    (("x", "out", "y", "in"),),
                    mapping,
                    "x",
                )
                expand_with_tentacles(graph, "v", rule, prefix="p")
                expected = [
                    Edge(
                        f"p_{mapping[e.u_port]}" if e.u == "v" else e.u,
                        e.u_port,
                        f"p_{mapping[e.v_port]}" if e.v == "v" else e.v,
                        e.v_port,
                    )
                    for e in edges
                ] + [Edge("p_x", "out", "p_y", "in")]
                assert graph.edges == expected
                assert all(e.u in graph.nodes and e.v in graph.nodes for e in graph.edges)
                if original_connected:
                    assert connected(graph)


def test_conservation_does_not_imply_connectivity() -> None:
    graph = HybridGraph(
        nodes={"l": Counter(), "v": Counter(a=1), "r": Counter()},
        edges=[Edge("l", "out", "v", "in"), Edge("v", "out", "r", "in")],
    )
    rule = Production(
        "disconnected",
        Counter(a=1),
        {"x": Counter(a=1), "y": Counter()},
        (),
        {"in": "x", "out": "y"},
        "x",
    )
    assert connected(graph) and rule.is_conservative()
    before = graph.total_multiset()
    expand_with_tentacles(graph, "v", rule, prefix="p")
    assert graph.total_multiset() == before
    assert not connected(graph)


def test_structural_receipt_matches_source() -> None:
    from scripts.book_trace import validate_receipt

    root = Path(__file__).resolve().parents[2]
    receipt = json.loads((root / "trace/receipts/tentacle-typing.json").read_text())
    source = (root / "lean/BookProofs/TentacleRewiring.lean").read_text()
    validate_receipt(receipt, source, "BookProofs.TentacleRewiring", "BookProofs.rewire_wellTyped")
