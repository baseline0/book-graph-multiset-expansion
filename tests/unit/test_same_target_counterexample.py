"""Disjoint guards do not ensure commutation under residual-anchor retargeting."""

from collections import Counter

from examples.hybrid_hrg_expansion import HybridGraph, Production, expand_with_tentacles


def test_disjoint_guards_can_disagree_when_following_the_residual_anchor() -> None:
    # This is an additional composition policy. The original target is removed
    # on each rewrite; the next rewrite explicitly follows the inserted anchor.
    p = Production(
        "p",
        Counter(a=1),
        {"x": Counter(a=1), "y": Counter()},
        (("x", "r", "y", "l"),),
        {"r": "x", "l": "x"},
        "x",
    )
    q = Production(
        "q",
        Counter(b=1),
        {"x": Counter(b=1), "y": Counter()},
        (("x", "r", "y", "l"),),
        {"r": "y", "l": "x"},
        "x",
    )

    def apply_in_order(rules: tuple[Production, Production]) -> tuple[HybridGraph, str]:
        graph = HybridGraph(nodes={"v": Counter(a=1, b=1)})
        target = "v"
        for rule in rules:
            mapping = expand_with_tentacles(graph, target, rule, prefix=rule.name)
            assert mapping
            target = mapping[rule.anchor_local_id]
        return graph, target

    pq, pq_anchor = apply_in_order((p, q))
    qp, qp_anchor = apply_in_order((q, p))
    assert pq.nodes[pq_anchor] == qp.nodes[qp_anchor] == Counter(a=1, b=1)
    assert pq.total_multiset() == qp.total_multiset() == Counter(a=1, b=1)
    # The uniquely labelled vertex has different outgoing degree, so even
    # renaming vertices cannot produce a label- and port-preserving isomorphism.
    assert sum(edge.u == pq_anchor for edge in pq.edges) == 1
    assert sum(edge.u == qp_anchor for edge in qp.edges) == 2
