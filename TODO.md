# Handoff TODO (Next Agent)

Prioritized tasks to continue **book-graph-multiset-expansion** cleanly. Each item includes its target files and verification oracle.

## 1. Build Expansion Stepper Widget (Chapter 4 Flagship)
- **Scope:** Create `widgets/expansion-stepper/` using pinned/vendored Cytoscape.js + pure `kernel.mjs` + `data.json` generated/validated from `examples/hybrid_hrg_expansion.py`, with `#example=<id>` URL hash state.
- **Oracle:** `tests/unit/test_widget_expansion_stepper.py` validates `data.json` against `HybridGraph` / `expand_with_tentacles`; `just test-widgets` passes.

## 2. Wire `tool-publish` Typst Build into `just build-site` & `pages.yml`
- **Scope:** Replace the static staging copy in `justfile` (`build-site`) and `.github/workflows/pages.yml` with `tool-publish` Typst HTML/PDF rendering of `book/`, keeping `widgets/` at relative paths so GitHub Pages project URLs work.
- **Oracle:** `just build-site && just publish-preview` produces `site/index.html` and `site/widgets/conservation-ledger/index.html` with zero broken relative links.

## 3. Seed Literature Corpus (`tool-lit-review` + `tool-rag`)
- **Scope:** Curate core HRG, NLC, reaction-system, and forbidden-induced-subgraph papers in `tool-lit-review`, index PDFs in `tool-rag`, and regenerate `book/references.bib` via `tool-lit-review export-bib`.
- **Oracle:** `just check-bib` passes with 0 errors/warnings and `@key` citations resolve in Chapters 1–4.

## 4. Equation-to-Code Traceability (`math-trace`)
- **Scope:** Register Chapter 3–4 equations (Lemma 3.1, $O_P(M)$, conservative/contractive/expansive inequalities) in `math-trace` linking prose formulas to `examples/operators.py`, `examples/hybrid_hrg_expansion.py`, and `lean/BookProofs/Conservation.lean`.
- **Oracle:** `math-trace` verification check passes against the book equations and Python/Lean symbols.

## 5. Expand Stub Chapters & Promote Lean Inclusion Lemma
- **Scope:** Draft `book/01-introduction.md`, `book/02-contraction-and-expansion.md`, `book/05-forbidden-subgraphs.md`, and `book/06-applications.md`; once `examples/operators.py` stabilizes, promote the pointwise inclusion lemma for $O_P(M)$ into `lean/BookProofs/Conservation.lean`.
- **Oracle:** `just check` passes (`lint`, `test`, `check-bib`, `test-widgets`, `lean-check`).
