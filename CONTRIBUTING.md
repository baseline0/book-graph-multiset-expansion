# Contributing

Thank you for your interest in **Multiset-Labelled Graph Expansion**.

## Licensing

- **Prose, chapters, and figures (`book/`, `figures/`):** Licensed under **CC BY 4.0**.
- **Executable examples, tests, and widgets (`examples/`, `tests/`, `widgets/`):** Licensed under **MIT**.

## Workflow & Local Checks

1. Keep modular drafts in `book/sections/` and register chapter placement and companions in `book/outline.yaml`.
2. Cite using `@key` directly in section files; `book/references.bib` is generated from `tool-lit-review` (`export-bib`), so please open an issue for reference corrections rather than hand-editing `.bib` entries.
3. Run the local verification gate before submitting changes:

```sh
just check
```

(`just check` runs `ruff` lint/format, `pytest tests/unit`, `scripts/check_bib.py`, `test-widgets`, and `lake build`.)
