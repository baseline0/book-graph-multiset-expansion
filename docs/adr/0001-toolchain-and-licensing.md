# ADR-0001: Typst via `tool-publish` and Dual Licensing

- **Status:** Accepted
- **Date:** 2027-01-01

## Context
The book requires mathematical typesetting, static HTML/PDF output, and clear licensing for both prose and executable code examples while staying aligned with the rest of the `baseline0` fleet.

## Decision
1. **Build toolchain:** Use **Typst via `tool-publish`** rather than introducing Quarto or mdBook, keeping one typesetting stack across papers and the book.
2. **Dual license:**
   - **Prose, chapters, figures, and manuscript source:** `CC BY 4.0` (free online edition + attribution for commercial/derived editions).
   - **Executable code examples (`examples/`, `tests/`):** `MIT`.
3. **External dependencies:** `math-trace` (MIT, `LICENSE` present) and `equations-history` (`pyproject.toml` declares MIT; add root `LICENSE` before redistributing exports) remain external dependencies rather than vendored copies.
