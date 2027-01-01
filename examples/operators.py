"""Minimal Operator protocol for the Chapter 3 faceted taxonomy."""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass
from typing import Literal, Protocol

Coverage = Literal["universal", "selective", "conditional"]
Effect = Literal["conservative", "contractive", "expansive", "mixed"]


class Operator(Protocol):
    """Protocol for multiset-level expansion operators O_P(M)."""

    coverage: Coverage
    effect: Effect

    def apply(self, multiset: Counter[str]) -> Counter[str]:
        """Return the transformed multiset O_P(M)."""
        ...


@dataclass(frozen=True)
class MultisetOperator:
    """Concrete operator supporting universal, selective, and conditional coverage."""

    coverage: Coverage
    effect: Effect
    element_fn: Callable[[str], Counter[str]]
    predicate: Callable[[str], bool] = lambda _sym: True
    guard: Counter[str] | None = None

    def apply(self, multiset: Counter[str]) -> Counter[str]:
        """Apply element_fn according to coverage; return multiset unchanged if guard fails."""
        if (
            self.coverage == "conditional"
            and self.guard is not None
            and not all(multiset[sym] >= cnt for sym, cnt in self.guard.items())
        ):
            return Counter(multiset)

        out: Counter[str] = Counter()
        for sym, count in multiset.items():
            if self.coverage == "universal" or self.predicate(sym):
                step = self.element_fn(sym)
                for target_sym, target_cnt in step.items():
                    out[target_sym] += target_cnt * count
            else:
                out[sym] += count
        return out
