# Multiset-Labelled Graph Expansion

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

- **`math-trace`**: Formal definitions, SymPy/Lean verification of rewrite invariants.
- **`equations-history`**: Historical formula provenance and citation cross-checks.
- **`tool-publish`**: Static HTML / PDF rendering (keeps generated build artifacts out of git).

## License

Text, figures, and manuscript sources © 2027 Mark Alexiuk, licensed under **CC BY 4.0**.  
Executable code examples under `examples/` and `tests/` are licensed under **MIT**. See [LICENSE](LICENSE).
