# Equation trace workflow

The chapter markers identify the six initial equations. Add an equation marker immediately before each display equation, then edit `registry.json` to associate each marker with implementation, test and, where available, Lean declarations. The scope text records the limits of each association. The generated files are `generated.json` and [REPORT.md](REPORT.md). A resolved declaration is a navigation aid. It does not prove that the implementation or theorem establishes the displayed equation.

## Local operation

Check out [math-trace](https://github.com/baseline0/math-trace) beside this repository, or set `MATH_TRACE_ROOT` to its checkout. CI pins the revision in `.github/workflows/trace.yml`; use that revision when reproducing CI.

    just trace-sync
    just trace-check
    just trace-report

Synchronization reads chapter, code, test and Lean sources without executing them. It records file digests and declaration lines. Changes to bound files require resynchronization and review. The check fails on missing references, unsafe paths, duplicate markers or stale generated output. Symbolic parsing is deliberately outside the synchronization gate. Lean builds and Python tests remain separate verification steps.

## Literature formula candidates

`literature-seeds.json` lists citation keys and DOIs, including sources awaiting licensed material. `literature.jsonl` contains imported candidate records in math-trace's formula-record format. The first two candidates come from Tikhon Pshenitsyn, *First-Order Intuitionistic Linear Logic and Hypergraph Languages* (2025), [DOI](https://doi.org/10.4230/LIPIcs.ICALP.2025.170), © the author, CC BY 4.0. The source is the publisher HTML, pinned by SHA-256 in each record. These are contextual definitions, not proofs of the book’s multiset claims. The source is listed here pending the literature service’s next bibliography export. A DOI or a bibliography entry does not grant permission to redistribute source text.

For a local TeX source whose license permits redistribution, verify the license and obtain its SHA-256 before importing:

    uv run --project ../math-trace --frozen python -m scripts.trace_cli import-tex \
      --source /path/to/licensed-source.tex --citation-key KEY \
      --licence CC-BY-4.0 --sha256 SHA256

The importer accepts CC-BY-4.0, CC0-1.0 or OWN, requires a registered citation key and matching source digest, and replaces candidates for that key. Register additional keys and their DOI in the seed file and keep the bibliography aligned. Review candidate formulas against the source and retain any required attribution before committing. The importer does not establish mathematical equivalence, proof or correctness. Source files are not copied into this repository. Record source access and attribution separately when needed.
