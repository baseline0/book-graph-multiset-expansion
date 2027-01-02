"""Bounded witnesses for a sufficient same-target residual-anchor policy."""

from collections import Counter
from copy import deepcopy
from itertools import combinations_with_replacement, product

from examples.hybrid_hrg_expansion import Edge, HybridGraph, Production, expand_with_tentacles


def test_anchor_coherent_rules_commute_under_residual_following() -> None:
    # Both rules route every port to their anchor, including ports on their
    # own inserted edges. Distinct prefixes give disjoint fresh allocations.
    p = Production(
        "p",
        Counter(a=1),
        {"x": Counter(a=1), "y": Counter()},
        (("x", "r", "y", "l"), ("x", "l", "x", "r")),
        {"l": "x", "r": "x"},
        "x",
    )
    q = Production(
        "q",
        Counter(b=1),
        {"x": Counter(b=1), "z": Counter()},
        (("z", "r", "x", "l"),),
        {"l": "x", "r": "x"},
        "x",
    )

    def run(host: HybridGraph, rules: tuple[Production, Production]) -> tuple[dict, Counter]:
        graph = deepcopy(host)
        target = "v"
        for rule in rules:
            ids = expand_with_tentacles(graph, target, rule, prefix=rule.name)
            assert ids
            target = ids[rule.anchor_local_id]

        # Identify the final residual anchor across the two orders.
        def rename(vertex: str) -> str:
            return "anchor" if vertex == target else vertex

        nodes = {rename(vertex): labels for vertex, labels in graph.nodes.items()}
        edges = Counter(Edge(rename(e.u), e.u_port, rename(e.v), e.v_port) for e in graph.edges)
        return nodes, edges

    incidences = list(product(("v", "w"), ("l", "r")))
    possible = [Edge(u, up, v, vp) for (u, up), (v, vp) in product(incidences, repeat=2)]
    count = 0
    for size in range(3):
        for edges in combinations_with_replacement(possible, size):
            host = HybridGraph({"v": Counter(a=2, b=2), "w": Counter()}, list(edges))
            assert run(host, (p, q)) == run(host, (q, p))
            count += 1
    assert count == 153
