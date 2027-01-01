# Multiset-Labelled Graph Expansion

> **Work in Progress (Early Draft):** Chapters 3–4 and the Conservation Ledger widget are active drafts; Chapters 1, 2, 5, and 6 are currently outlines. Section-level verification status (`stub` / `draft` / `verified`) is tracked in [book/outline.yaml](book/outline.yaml).

An open book exploring **multiset-valued, attributed node- and hyperedge-replacement graph grammars**—starting from a single node carrying a multiset, expanding via multiset-driven subgraph insertion rules, and studying the resulting graph languages, forbidden induced subgraph characterizations, and real-world applications.

## Structure

```text
book-graph-multiset-expansion/
├── README.md
├── LICENSE                  # Dual license: CC BY 4.0 (prose/figures) + MIT (code examples)
├── CITATION.cff
├── justfile
├── book/                    # Chapter sources & bibliography
│   ├── index.md
│   ├── 01-introduction.md
│   ├── 02-contraction-and-expansion.md
│   ├── 03-multisets-and-labels.md
│   ├── 04-graph-grammars.md
│   ├── 05-forbidden-subgraphs.md
│   ├── 06-applications.md
│   └── references.bib
├── figures/                 # Generated / curated diagrams
├── examples/                # Self-contained runnable Python examples
└── tests/unit/              # Verification tests for book examples
```

## Supporting Tooling

- **`tool-lit-review` + `tool-rag`**: Literature acquisition, `export-bib` generation of `book/references.bib`, and local PDF RAG indexing.
- **`math-trace`**: Formal definitions, equation-to-code traceability, and verification of rewrite invariants.
- **`equations-history`**: Historical formula provenance and citation cross-checks.
- **`tool-publish`**: Static HTML / PDF rendering (keeps generated build artifacts out of git).

## References

`book/references.bib` is generated from `tool-lit-review` (`export-bib`) and validated offline by `just check-bib`. Please open an issue for reference corrections rather than hand-editing generated entries.

## License

Text, figures, and manuscript sources © 2027 Mark Alexiuk, licensed under **CC BY 4.0**.  
Executable code examples under `examples/` and `tests/` are licensed under **MIT**. See [LICENSE](LICENSE).
