# Task runner for book-graph-multiset-expansion

set shell := ["bash", "-euo", "pipefail", "-c"]

# List recipes
default:
    @just --list

# Run unit tests
test:
    uv run pytest tests/unit -q

# Lint Python examples and tests
lint:
    uv run ruff check examples tests
    uv run ruff format --check examples tests

# Typecheck and verify Lean 4 formalization
lean-check:
    cd lean && lake build

# Run minimal and Chapter 4 companion examples
example:
    uv run python examples/minimal_expansion.py
    uv run python examples/hybrid_hrg_expansion.py

# Validate book/references.bib and cited keys
check-bib:
    uv run python scripts/check_bib.py

# Run all local verification gates
check: lint test check-bib lean-check
