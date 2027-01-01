"""Unit tests for the minimal Operator interface (universal, selective, conditional)."""

from __future__ import annotations

from collections import Counter

from examples.operators import MultisetOperator, Operator


def test_universal_conservative_substitution_preserves_count() -> None:
    op: Operator = MultisetOperator(
        coverage="universal",
        effect="conservative",
        element_fn=lambda sym: Counter({sym.upper(): 1}),
    )
    result = op.apply(Counter({"a": 2, "b": 1}))
    assert result == Counter({"A": 2, "B": 1})


def test_selective_operator_leaves_unselected_elements_unchanged() -> None:
    op = MultisetOperator(
        coverage="selective",
        effect="expansive",
        predicate=lambda sym: sym == "a",
        element_fn=lambda sym: Counter({sym: 2}),
    )
    result = op.apply(Counter({"a": 2, "b": 1}))
    assert result == Counter({"a": 4, "b": 1})


def test_conditional_operator_noops_when_guard_absent() -> None:
    op = MultisetOperator(
        coverage="conditional",
        effect="contractive",
        guard=Counter({"a": 2}),
        predicate=lambda sym: sym == "b",
        element_fn=lambda _sym: Counter(),
    )
    assert op.apply(Counter({"a": 1, "b": 3})) == Counter({"a": 1, "b": 3})
    assert op.apply(Counter({"a": 2, "b": 3})) == Counter({"a": 2})
