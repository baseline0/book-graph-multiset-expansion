# Task runner for book-graph-multiset-expansion

set shell := ["bash", "-euo", "pipefail", "-c"]

# List recipes
default:
    @just --list

# Run example verification tests
test:
    uv run --with pytest pytest tests/unit -q

# Run minimal expansion example
example:
    uv run python examples/minimal_expansion.py
