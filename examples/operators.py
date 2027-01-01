"""Minimal Operator protocol and derived regime classifier for Chapter 3."""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from enum import StrEnum
from typing import Literal, Protocol

Coverage = Literal["universal", "selective"]


class Effect(StrEnum):
    """Conservation regime derived from comparing before and after multisets."""

    CONSERVATIVE = "conservative"
    CONTRACTIVE = "contractive"
    EXPANSIVE = "expansive"
    MIXED = "mixed"


def _normalize(multiset: Counter[str]) -> Counter[str]:
    """Drop zero-count entries so pointwise Counter comparisons stay exact."""
    return Counter({k: v for k, v in multiset.items() if v > 0})


def classify_effect(before: Counter[str], after: Counter[str]) -> Effect:
    """Derive conservation regime by pointwise multiset inclusion (not cardinality)."""
    b = _normalize(before)
    a = _normalize(after)
    if a == b:
        return Effect.CONSERVATIVE
    if a <= b:
        return Effect.CONTRACTIVE
    if b <= a:
        return Effect.EXPANSIVE
    return Effect.MIXED


class Operator(Protocol):
    """Protocol for multiset-level expansion operators O_P(M)."""

    coverage: Coverage

    def apply(self, multiset: Counter[str]) -> Counter[str]:
        """Return the transformed multiset O_P(M)."""
        ...


def observed_effect(op: Operator, multiset: Counter[str]) -> Effect:
    """Compute the conservation regime from running ``op.apply(multiset)``."""
    return classify_effect(multiset, op.apply(multiset))


@dataclass(frozen=True)
class MultisetOperator:
    """Concrete operator separating element-level coverage from rule-level guard."""

    coverage: Coverage
    element_fn: Callable[[str], Counter[str]]
    predicate: Callable[[str], bool] = lambda _sym: True
    guard: Counter[str] | None = None

    def apply(self, multiset: Counter[str]) -> Counter[str]:
        """Apply element_fn according to coverage if optional rule guard holds."""
        norm = _normalize(multiset)
        if self.guard is not None and not (_normalize(self.guard) <= norm):
            return Counter(norm)

        out: Counter[str] = Counter()
        for sym, count in norm.items():
            if self.coverage == "universal" or self.predicate(sym):
                step = _normalize(self.element_fn(sym))
                for target_sym, target_cnt in step.items():
                    out[target_sym] += target_cnt * count
            else:
                out[sym] += count
        return _normalize(out)
