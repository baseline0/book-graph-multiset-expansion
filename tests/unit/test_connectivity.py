"""Connectivity witnesses for the undirected projection of a guarded rewrite."""

from collections import Counter

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def connected(graph: HybridGraph) -> bool:
    if not graph.nodes:
        return False
    seen = {next(iter(graph.nodes))}
    while True:
        expanded = seen | {v for e in graph.edges for u, v in ((e.u, e.v), (e.v, e.u)) if u in seen}
        if expanded == seen:
            return len(seen) == len(graph.nodes)
        seen = expanded


def test_connected_insertion_on_longer_host() -> None:
    graph = HybridGraph(
        nodes={v: Counter(a=1) for v in ("a", "b", "v", "c", "d")},
        edges=[
            Edge("a", "r", "b", "l"),
            Edge("b", "r", "v", "in"),
            Edge("v", "out", "c", "l"),
            Edge("c", "r", "d", "l"),
        ],
    )
    rule = Production(
        "chain",
        Counter(a=1),
        {"x": Counter(a=1), "y": Counter(), "z": Counter()},
        (("x", "r", "y", "l"), ("y", "r", "z", "l")),
        {"in": "x", "out": "z"},
        "x",
    )
    assert connected(graph)
    before = graph.total_multiset()
    expand_with_tentacles(graph, "v", rule, prefix="p")
    assert connected(graph)
    assert graph.total_multiset() == before


def test_disconnected_insertion_can_still_preserve_connectivity() -> None:
    # The outside edge provides a route between the two attachment points.
    graph = HybridGraph(
        nodes={"l": Counter(), "v": Counter(a=1), "r": Counter()},
        edges=[Edge("l", "r", "v", "in"), Edge("v", "out", "r", "l"), Edge("l", "r", "r", "l")],
    )
    rule = Production(
        "split",
        Counter(a=1),
        {"x": Counter(a=1), "y": Counter()},
        (),
        {"in": "x", "out": "y"},
        "x",
    )
    assert connected(graph)
    expand_with_tentacles(graph, "v", rule, prefix="p")
    assert connected(graph)


def test_connectivity_receipt_matches_lean_source() -> None:
    import json
    from pathlib import Path

    from scripts.book_trace import validate_receipt

    root = Path(__file__).resolve().parents[2]
    receipt = json.loads((root / "trace/receipts/undirected-connectivity.json").read_text())
    source = (root / "lean/BookProofs/Connectivity.lean").read_text()
    validate_receipt(receipt, source, "BookProofs.Connectivity", "BookProofs.rewire_connected")
