# Equation trace workflow

Add an equation marker before each display equation and register its chapter,
Python, test and optional Lean declarations in `registry.json`. The scope text
states what the binding covers. The generated files are `generated.json` and
[REPORT.md](REPORT.md). Resolving a declaration does not prove equivalence
between the declaration and the displayed equation.

## Local operation

Check out [math-trace](https://github.com/baseline0/math-trace) beside this
repository, or set `MATH_TRACE_ROOT` to its checkout. CI pins the revision in
`.github/workflows/trace.yml`.

    just trace-sync
    just trace-check
    just trace-report

The check validates markers, source hashes, declarations, literature records
and the stored pilot receipt. Symbolic normalization is outside this gate.
Python tests and Lean builds remain separate checks.

## Literature

`literature-seeds.json` records source status. Courcelle and Ehrig are
`attribution_only`. Their bibliographic entries do not authorize extraction.
Pshenitsyn's *First-Order Intuitionistic Linear Logic and Hypergraph
Languages* (2025), [DOI](https://doi.org/10.4230/LIPIcs.ICALP.2025.170),
© Tikhon Pshenitsyn, CC BY 4.0, is `extractable_licensed`. Its publisher HTML
is pinned by SHA-256. Four candidate notations from Definitions 7–8 are
recorded in `literature.jsonl` with source locators. The HTML is not bundled.

`literature-links.json` records candidate relationships and their scope.
Use `equivalent_definition` only after checking equivalence under the
stated conventions. Use `adaptation` for a stated modification and
`contextual_connection` for background. Record `pending_lean` when the book
has no Lean binding. Review the relationship before marking it reviewed.

For an explicitly licensed local TeX artifact, register its URL, DOI,
license, format and SHA-256 in the seed manifest. Supply a JSON locator map
keyed by the starting line of each display formula, with `section` and
`definition_or_theorem_no` fields. Then run

    uv run --project ../math-trace --frozen python -m scripts.trace_cli import-tex \
      --source /path/to/source.tex --locators /path/to/locators.json \
      --citation-key KEY --licence CC-BY-4.0 --sha256 SHA256

The importer replaces candidates for that key. It refuses unregistered,
attribution-only, mismatched or non-TeX sources. Review transcriptions and
retain attribution before committing.

## Lean replay

The [pilot receipt](receipts/CH4-E02.json) records a successful build, fresh
replay, declaration type and axiom inspection at the recorded revision.
The theorem assumes the target label equals the rule's left-hand side.
It does not establish residual-label handling or tentacle rewiring.

With a trusted Lean 4.35.0 installation and a sibling
[lean-hardness-probe](https://github.com/baseline0/lean-hardness-probe), run

    just trace-lean-pilot

Set `LEAN_PROBE_ROOT` if the probe checkout is elsewhere. This command runs
Lake and Lean code from the book and writes the complete local receipt and
bounded logs under gitignored `working/`. Review a fresh receipt before
replacing the tracked evidence. The stored content digest protects the
recorded fields against accidental changes; it does not authenticate the
producer or prove correspondence to prose.

## Before committing chapter or source changes

Run `just trace-sync` after changing a registered chapter or referenced
source. Review the generated digest changes, then run `just check-with-trace`
for the local book and trace checks. Set `MATH_TRACE_ROOT` if the sibling
checkout is elsewhere.
