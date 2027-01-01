# ADR-0003: Layered Verification and Lean 4 Appendix Scope

- **Status:** Accepted
- **Date:** 2027-01-01

## Context
Formalizing graph rewriting in Lean 4 from scratch is slow, whereas exploring rules in Python and checking concrete subgraph witnesses is fast.

## Decision
Separate concerns across five layers:
1. **Prose & typeset math:** Typst via `tool-publish`.
2. **Executable examples & exploration:** Python 3.13 (`examples/`, `tests/unit/`).
3. **Symbolic checks & invariants:** `math-trace` / SymPy.
4. **Forbidden induced subgraph witnesses:** `tool-subgraph-verifier`.
5. **Formal proofs (verification appendix only):** Lean 4 + Mathlib, applied **only** after a definition or theorem stabilizes (first target: finite multiset-labelled graph, single expansion step, multiset conservation proof, and stated local confluence theorem).

`claims.yaml` (if added) is restricted strictly to formal theorems, invariants, and benchmark results—never narrative prose.
