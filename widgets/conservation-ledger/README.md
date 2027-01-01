# Conservation Ledger Widget

Companion widget to **Chapter 3, Lemma 3.1 (Local Multiset Conservation)** and `lean/BookProofs/Conservation.lean`.

## What It Demonstrates

For an expansion replacing vertex $v$ (multiset $M$) with subgraph $H$ (vertex labels $\ell(w)$):
- **Conservative:** $\sum_{w \in V(H)} \ell(w) = M$
- **Contractive:** $\sum_{w \in V(H)} \ell(w) \le M$ (pointwise)
- **Expansive:** $M \le \sum_{w \in V(H)} \ell(w)$ (pointwise)
- **Mixed:** neither inclusion direction holds (including equal-cardinality swaps like $\{a, a\} \to \{a, b\}$)

## Files

- `kernel.mjs` — pure ES module computing allocation sums, pointwise regime classification, and symbol diffs
- `data.json` — example rules validated against `examples/operators.py` in `tests/unit/test_widget_conservation_ledger.py`
- `index.html`, `style.css`, `widget.js` — zero-dependency static UI with `#example=<id>` URL hash state
