# Task runner for book-graph-multiset-expansion

set shell := ["bash", "-euo", "pipefail", "-c"]

# List recipes
default:
    @just --list

# Install Python dev dependencies and pre-commit hooks
setup:
    uv sync
    pre-commit install

# Format Python examples, tests, and scripts
fmt:
    uv run ruff format examples tests scripts

# Run unit tests
test:
    uv run pytest tests/unit -q

# Lint Python examples, tests, and scripts
lint:
    uv run ruff check examples tests scripts
    uv run ruff format --check examples tests scripts

# Validate book/references.bib and cited keys
check-bib:
    uv run python scripts/check_bib.py

# Verify widget JS kernels against their data.json fixtures
test-widgets:
    node --input-type=module -e 'import fs from "node:fs"; import assert from "node:assert/strict"; import { sumAllocations, classifyRegime, computeDiff } from "./widgets/conservation-ledger/kernel.mjs"; const data = JSON.parse(fs.readFileSync("./widgets/conservation-ledger/data.json", "utf8")); for (const ex of data.examples) { const after = sumAllocations(ex.allocations); assert.equal(classifyRegime(ex.before, after), ex.expected_regime); assert.ok(computeDiff(ex.before, after).length > 0); } console.log("widget conservation-ledger OK:", data.examples.length, "examples");'

# Typecheck and verify Lean 4 formalization
lean-check:
    cd lean && lake build

# Run minimal and Chapter 4 companion examples
example:
    uv run python examples/minimal_expansion.py
    uv run python examples/hybrid_hrg_expansion.py

# Stage book sources and static widgets into site/ for preview or Pages
build-site:
    rm -rf site
    mkdir -p site/book site/widgets
    cp -R book/. site/book/
    cp -R widgets/. site/widgets/
    cp README.md site/README.md

# Preview staged site locally on port 8000
serve: build-site
    uv run python -m http.server 8000 --directory site

# Verify staged site/ artifacts before publishing
publish-preview: build-site
    test -f site/book/index.md
    test -f site/widgets/conservation-ledger/index.html
    @echo "publish-preview OK: site/ staged cleanly"

# Run all local verification gates
check: lint test check-bib test-widgets lean-check

# Equation trace tools use a sibling math-trace checkout.
math_trace_root := env_var_or_default("MATH_TRACE_ROOT", "../math-trace")
trace-sync:
    uv run --project "{{math_trace_root}}" --frozen python -m scripts.trace_cli sync

trace-check:
    uv run --project "{{math_trace_root}}" --frozen python -m scripts.trace_cli check

trace-report:
    uv run --project "{{math_trace_root}}" --frozen python -m scripts.trace_cli report

# Run the trusted local Lean project through the external probe.
lean_probe_root := env_var_or_default("LEAN_PROBE_ROOT", "../lean-hardness-probe")

trace-lean-pilot:
    mkdir -p working
    uv run --project "{{lean_probe_root}}" --frozen lean-hardness-probe inspect-lean --project lean --module BookProofs.Conservation --declaration BookProofs.expansion_preserves_total_label > working/CH4-E02-inspection.json

# Run the book gates and the sibling math-trace check used by CI.
check-with-trace: check trace-check

# Compare bounded Python residual-anchor counts with the Lean model.
check-anchor-correspondence: lean-check
    uv run python -m scripts.check_anchor_correspondence
