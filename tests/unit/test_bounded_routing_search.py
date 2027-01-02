"""Bounded same-target routing search. This is a finite experiment, not a proof."""

from collections import Counter
from itertools import combinations_with_replacement, permutations, product

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def run_order(edges: tuple[Edge, ...], rules: tuple[Production, Production]) -> tuple[dict, Counter]:
    graph = HybridGraph({"v": Counter(a=1, b=1), "w": Counter()}, list(edges))
    target = "v"
    for rule in rules:
        ids = expand_with_tentacles(graph, target, rule, prefix=rule.name)
        assert ids
        target = ids[rule.anchor_local_id]

    def rename(vertex: str) -> str:
        return "anchor" if vertex == target else vertex

    return (
        {rename(vertex): label for vertex, label in graph.nodes.items()},
        Counter(Edge(rename(e.u), e.u_port, rename(e.v), e.v_port) for e in graph.edges),
    )


def routing_search() -> dict[str, int]:
    ports = ("l", "r")
    maps = [dict(zip(ports, destinations, strict=True)) for destinations in product(("x", "y"), repeat=2)]
    endpoints = list(product(("v", "w"), ports))
    possible = [Edge(u, up, v, vp) for (u, up), (v, vp) in product(endpoints, repeat=2)]
    hosts = [edges for size in range(3) for edges in combinations_with_replacement(possible, size)]
    total = unequal = universally_equal = 0
    for p_map, q_map in product(maps, repeat=2):
        p = Production("p", Counter(a=1), {"x": Counter(a=1), "y": Counter()}, (("x", "r", "y", "l"),), p_map, "x")
        q = Production("q", Counter(b=1), {"x": Counter(b=1), "y": Counter()}, (("x", "r", "y", "l"),), q_map, "x")
        equal_for_all_hosts = True
        for edges in hosts:
            equal = run_order(edges, (p, q)) == run_order(edges, (q, p))
            total += 1
            unequal += not equal
            equal_for_all_hosts &= equal
        universally_equal += equal_for_all_hosts
    return {
        "hosts": len(hosts),
        "routing_pairs": len(maps) ** 2,
        "comparisons": total,
        "unequal": unequal,
        "pairs_equal_on_all_hosts": universally_equal,
    }


def test_bounded_routing_search_finds_both_outcomes() -> None:
    result = routing_search()
    assert result["hosts"] == 153
    assert result["comparisons"] == 2448
    assert 0 < result["unequal"] < result["comparisons"]
    assert 0 < result["pairs_equal_on_all_hosts"] < result["routing_pairs"]


def canonical_graph(graph: tuple[dict, Counter], *, directed: bool) -> tuple:
    """Canonicalize this fixture's fresh vertices, keeping host w and residual anchor fixed."""
    nodes, edges = graph
    fresh = sorted(set(nodes) - {"w", "anchor"})
    candidates = []
    for order in permutations(fresh):
        names = {"w": "host:w", "anchor": "anchor"}
        names.update({vertex: f"fresh:{i}" for i, vertex in enumerate(order)})
        labels = tuple(sorted((names[v], tuple(sorted(label.items()))) for v, label in nodes.items()))
        encoded_edges = []
        for edge, count in edges.items():
            endpoints = ((names[edge.u], edge.u_port), (names[edge.v], edge.v_port))
            if not directed:
                endpoints = tuple(sorted(endpoints))
            encoded_edges.extend([endpoints] * count)
        candidates.append((labels, tuple(sorted(encoded_edges))))
    return min(candidates)


def canonical_routing_search() -> dict[str, int]:
    ports = ("l", "r")
    maps = [dict(zip(ports, destinations, strict=True)) for destinations in product(("x", "y"), repeat=2)]
    endpoints = list(product(("v", "w"), ports))
    possible = [Edge(u, up, v, vp) for (u, up), (v, vp) in product(endpoints, repeat=2)]
    hosts = [edges for size in range(3) for edges in combinations_with_replacement(possible, size)]
    counts = {
        "comparisons": 0,
        "fixed_id_directed_different": 0,
        "canonical_directed_different": 0,
        "canonical_undirected_different": 0,
        "directed_pairs_equal_all_hosts": 0,
        "undirected_pairs_equal_all_hosts": 0,
        "sufficient_condition_pairs": 0,
        "sufficient_condition_fixed_id_failures": 0,
    }
    for p_map, q_map in product(maps, repeat=2):
        p = Production("p", Counter(a=1), {"x": Counter(a=1), "y": Counter()}, (("x", "r", "y", "l"),), p_map, "x")
        q = Production("q", Counter(b=1), {"x": Counter(b=1), "y": Counter()}, (("x", "r", "y", "l"),), q_map, "x")
        sufficient = p_map["r"] == q_map["r"] == "x" and all(p_map[port] == "x" or q_map[port] == "x" for port in ports)
        counts["sufficient_condition_pairs"] += sufficient
        directed_all = undirected_all = True
        for edges in hosts:
            pq, qp = run_order(edges, (p, q)), run_order(edges, (q, p))
            directed_equal = canonical_graph(pq, directed=True) == canonical_graph(qp, directed=True)
            undirected_equal = canonical_graph(pq, directed=False) == canonical_graph(qp, directed=False)
            counts["comparisons"] += 1
            counts["fixed_id_directed_different"] += pq != qp
            counts["sufficient_condition_fixed_id_failures"] += sufficient and pq != qp
            counts["canonical_directed_different"] += not directed_equal
            counts["canonical_undirected_different"] += not undirected_equal
            directed_all &= directed_equal
            undirected_all &= undirected_equal
        counts["directed_pairs_equal_all_hosts"] += directed_all
        counts["undirected_pairs_equal_all_hosts"] += undirected_all
    return counts


def test_canonical_graph_ignores_fresh_ids_and_undirected_orientation() -> None:
    a = ({"anchor": Counter(a=1), "w": Counter(), "p": Counter()}, Counter([Edge("anchor", "r", "p", "l")]))
    b = ({"anchor": Counter(a=1), "w": Counter(), "q": Counter()}, Counter([Edge("q", "l", "anchor", "r")]))
    assert canonical_graph(a, directed=False) == canonical_graph(b, directed=False)
    assert canonical_graph(a, directed=True) != canonical_graph(b, directed=True)


def test_canonical_routing_search() -> None:
    result = canonical_routing_search()
    assert result["comparisons"] == 2448
    assert result["fixed_id_directed_different"] == 1934
    assert result["canonical_directed_different"] == 1420
    assert result["canonical_undirected_different"] == 1420
    assert result["directed_pairs_equal_all_hosts"] == 6
    assert result["undirected_pairs_equal_all_hosts"] == 6
    assert result["sufficient_condition_pairs"] == 3
    assert result["sufficient_condition_fixed_id_failures"] == 0


if __name__ == "__main__":
    print(routing_search())
    print(canonical_routing_search())
