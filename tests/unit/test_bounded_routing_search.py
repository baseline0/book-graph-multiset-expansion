"""Bounded same-target routing search. This is a finite experiment, not a proof."""

from collections import Counter
from itertools import combinations_with_replacement, product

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


if __name__ == "__main__":
    print(routing_search())
