"""Compare the Python residual-anchor rewrite with Lean's pointwise count model.

This bounded executable check covers one label at a time and a single
inserted anchor per production. It does not prove Python-Lean equivalence.
Run after `lake build` from the lean directory.
"""

from __future__ import annotations

import itertools
import subprocess
from collections import Counter
from pathlib import Path

from examples.hybrid_hrg_expansion import HybridGraph, Production, expand_with_tentacles

ROOT = Path(__file__).resolve().parents[1]


def cases() -> list[tuple[int, int, int, int, int]]:
    """Enumerate small jointly eligible guard budgets."""
    return [(m, gp, gq, ip, iq) for m, gp, gq, ip, iq in itertools.product(range(4), repeat=5) if gp + gq <= m]


def python_order(m: int, first_guard: int, second_guard: int, first_label: int, second_label: int):
    graph = HybridGraph(nodes={"v": Counter(a=m)})
    first = Production("p", Counter(a=first_guard), {"x": Counter(a=first_label)}, (), {}, "x")
    second = Production("q", Counter(a=second_guard), {"x": Counter(a=second_label)}, (), {}, "x")
    first_result = expand_with_tentacles(graph, "v", first, prefix="p")
    if not first_result:
        return False, False, None
    target = first_result["x"]
    second_result = expand_with_tentacles(graph, target, second, prefix="q")
    if not second_result:
        return True, False, None
    return True, True, graph.nodes[second_result["x"]]["a"]


def main() -> None:
    rows = cases()
    args = [str(n) for row in rows for n in row]
    result = subprocess.run(
        ["lake", "env", "lean", "--run", "AnchorCorrespondenceMain.lean", *args],
        cwd=ROOT / "lean",
        check=True,
        capture_output=True,
        text=True,
    )
    outputs = result.stdout.splitlines()
    if len(outputs) != len(rows):
        raise AssertionError(f"Lean emitted {len(outputs)} rows for {len(rows)} cases")
    for row, output in zip(rows, outputs, strict=True):
        m, gp, gq, ip, iq = row
        pq = python_order(m, gp, gq, ip, iq)
        qp = python_order(m, gq, gp, iq, ip)
        expected = ",".join(str(value).lower() for value in (*pq, *qp))
        if output != expected:
            raise AssertionError(f"{row}: Lean {output!r}, Python {expected!r}")
    print(f"Anchor count correspondence: {len(rows)} bounded cases passed")


if __name__ == "__main__":
    main()
