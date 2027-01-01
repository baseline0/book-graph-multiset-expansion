"""Validate widgets/conservation-ledger/data.json against Python classify_effect."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from examples.operators import classify_effect

DATA_PATH = Path(__file__).resolve().parents[2] / "widgets" / "conservation-ledger" / "data.json"


def test_conservation_ledger_data_matches_python_classifier() -> None:
    payload = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    examples = payload["examples"]
    assert len(examples) == 4

    seen_regimes: set[str] = set()
    for ex in examples:
        before = Counter(ex["before"])
        after: Counter[str] = Counter()
        for vertex_ms in ex["allocations"].values():
            after += Counter(vertex_ms)
        observed = classify_effect(before, after).value
        assert observed == ex["expected_regime"], f"{ex['id']}: expected {ex['expected_regime']}, got {observed}"
        seen_regimes.add(observed)

    assert seen_regimes == {"conservative", "contractive", "expansive", "mixed"}
