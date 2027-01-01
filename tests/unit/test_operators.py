"""Unit tests for the minimal Operator interface and derived conservation regimes."""

from __future__ import annotations

from collections import Counter

from examples.operators import Effect, MultisetOperator, Operator, classify_effect, observed_effect


def test_duplicate_labels_behave_as_multiset_not_set() -> None:
    op: Operator = MultisetOperator(
        coverage="universal",
        element_fn=lambda sym: Counter({sym: 2}),
    )
    result = op.apply(Counter({"a": 2, "b": 1}))
    assert result == Counter({"a": 4, "b": 2})
    assert observed_effect(op, Counter({"a": 2, "b": 1})) == Effect.EXPANSIVE


def test_selective_deletion_can_produce_empty_multiset() -> None:
    op = MultisetOperator(
        coverage="selective",
        predicate=lambda sym: sym in {"a", "b"},
        element_fn=lambda _sym: Counter(),
    )
    result = op.apply(Counter({"a": 2, "b": 1}))
    assert result == Counter()
    assert observed_effect(op, Counter({"a": 2, "b": 1})) == Effect.CONTRACTIVE


def test_selective_copy_preserves_untouched_elements_as_conservative() -> None:
    op = MultisetOperator(
        coverage="selective",
        predicate=lambda sym: sym == "a",
        element_fn=lambda sym: Counter({sym: 1}),
    )
    m = Counter({"a": 2, "b": 1})
    assert op.apply(m) == m
    assert observed_effect(op, m) == Effect.CONSERVATIVE


def test_selective_consumption_removes_only_selected_elements() -> None:
    op = MultisetOperator(
        coverage="selective",
        predicate=lambda sym: sym == "b",
        element_fn=lambda _sym: Counter(),
    )
    m = Counter({"a": 2, "b": 3})
    assert op.apply(m) == Counter({"a": 2})
    assert observed_effect(op, m) == Effect.CONTRACTIVE


def test_pointwise_incomparability_same_cardinality_is_mixed() -> None:
    """{a, a} and {a, b} have equal cardinality (2 == 2) but neither is a submultiset."""
    op = MultisetOperator(
        coverage="universal",
        element_fn=lambda sym: Counter({"a": 1, "b": 1}) if sym == "a" else Counter(),
    )
    before = Counter({"a": 2})
    after = Counter({"a": 1, "b": 1})
    assert sum(before.values()) == sum(after.values()) == 2
    assert classify_effect(before, after) == Effect.MIXED
    assert op.apply(Counter({"a": 1})) == after


def test_mixed_regime_consumes_a_and_produces_c() -> None:
    op = MultisetOperator(
        coverage="universal",
        element_fn=lambda sym: Counter({"c": 1}) if sym == "a" else Counter({sym: 1}),
    )
    m = Counter({"a": 1, "b": 1})
    assert op.apply(m) == Counter({"b": 1, "c": 1})
    assert observed_effect(op, m) == Effect.MIXED


def test_rule_guard_precondition_is_independent_of_coverage() -> None:
    op = MultisetOperator(
        coverage="selective",
        guard=Counter({"a": 2}),
        predicate=lambda sym: sym == "b",
        element_fn=lambda _sym: Counter(),
    )
    assert op.apply(Counter({"a": 1, "b": 3})) == Counter({"a": 1, "b": 3})
    assert observed_effect(op, Counter({"a": 1, "b": 3})) == Effect.CONSERVATIVE
    assert op.apply(Counter({"a": 2, "b": 3})) == Counter({"a": 2})
    assert observed_effect(op, Counter({"a": 2, "b": 3})) == Effect.CONTRACTIVE
