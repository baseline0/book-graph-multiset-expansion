"""Hermetic checks for the book's trace contract."""

import pytest

from scripts.book_trace import (
    build_registry,
    equation,
    python_line,
    reference,
    render_json,
    safe_path,
    sha256,
    validate_links,
    validate_literature,
    validate_markers,
    validate_receipt,
)


def test_equation_requires_unique_marker_and_display():
    text = "intro\n<!-- eq:CH3-E01 -->\n> $$x=y$$\n"
    assert equation(text, "CH3-E01") == ("$$x=y$$", 3)
    with pytest.raises(ValueError, match="exactly one"):
        equation(text + text, "CH3-E01")
    with pytest.raises(ValueError, match="no display"):
        equation("<!-- eq:CH3-E01 -->\nprose", "CH3-E01")


@pytest.mark.parametrize("path", ["../secret", "/tmp/file", "a/../b", "./x", ""])
def test_paths_must_be_repository_relative(path):
    with pytest.raises(ValueError, match="unsafe"):
        safe_path(path)


def test_references_resolve_without_executing_source():
    source = "raise RuntimeError()\nclass C:\n    def f(self):\n        pass\n"
    assert python_line(source, "C.f") == 3
    ref = reference("a.py:C.f", "python", {"a.py": source})
    assert ref["sha256"] == sha256(source)
    assert ref["line"] == 3
    assert reference("a.lean:proof", "lean", {"a.lean": "\ntheorem proof : True := by trivial\n"})["line"] == 2
    with pytest.raises(ValueError, match="missing"):
        python_line(source, "C.missing")


def test_registry_rejects_duplicate_ids_and_missing_scope():
    entry = {"id": "CH3-E01", "chapter": "chapter.md", "python": ["a.py:f"], "scope": "bounded"}
    sources = {"chapter.md": "<!-- eq:CH3-E01 -->\n$$x=y$$", "a.py": "def f(): pass"}

    def factory(latex, identifier, chapter, line, digest):
        return {"latex": latex}

    data = build_registry([entry], sources, factory)
    assert data["equations"][0]["references"]["python"][0]["line"] == 1
    assert render_json(data) == render_json(build_registry([entry], sources, factory))
    with pytest.raises(ValueError, match="duplicate"):
        build_registry([entry, entry], sources, factory)
    with pytest.raises(ValueError, match="scope"):
        build_registry([{**entry, "scope": ""}], sources, factory)


def test_literature_requires_registered_source_and_license():
    seed = {
        "citation_key": "paper",
        "license_status": "extractable_licensed",
        "license_id": "CC-BY-4.0",
        "sha256": "a" * 64,
        "source_url": "https://example.org",
        "doi": "10.example/x",
    }
    row = {
        "record_id": "r",
        "latex": "$$x$$",
        "source": {
            "paper_id": "paper",
            "source_sha256": "a" * 64,
            "licence": "CC-BY-4.0",
            "url": "https://example.org",
        },
        "locator": {"section": "2", "definition_or_theorem_no": "Definition 1"},
    }
    validate_literature([row], [seed])
    with pytest.raises(ValueError, match="duplicate"):
        validate_literature([row, row], [seed])
    with pytest.raises(ValueError, match="extractable"):
        validate_literature([row], [{**seed, "license_status": "attribution_only"}])
    with pytest.raises(ValueError, match="digest"):
        validate_literature([{**row, "source": {**row["source"], "source_sha256": ""}}], [seed])
    with pytest.raises(ValueError, match="locator"):
        validate_literature([{**row, "locator": {}}], [seed])


def test_markers_must_be_registered_in_their_chapter():
    entries = [{"chapter": "book/a.md", "id": "CH3-E01"}]
    chapters = {"book/a.md": "<!-- eq:CH3-E01 -->\n$$x$$"}
    validate_markers(chapters, entries)
    with pytest.raises(ValueError, match="unregistered"):
        validate_markers({**chapters, "book/b.md": "<!-- eq:CH3-E02 -->"}, entries)
    with pytest.raises(ValueError, match="missing"):
        validate_markers({}, entries)


def test_relationships_require_real_bindings_and_explicit_lean_status():
    entries = [{"id": "CH4-E01", "python": ["a.py:f"], "tests": ["t.py:test_f"], "lean": []}]
    rows = [{"record_id": "r"}]
    link = {
        "equation_id": "CH4-E01",
        "source_record_id": "r",
        "relation_kind": "contextual_connection",
        "delta": "Different rewrite semantics.",
        "review_status": "candidate",
        "lean_status": "pending_lean",
    }
    validate_links([link], rows, entries)
    with pytest.raises(ValueError, match="Lean status"):
        validate_links([{**link, "lean_status": "bound"}], rows, entries)
    with pytest.raises(ValueError, match="relation kind"):
        validate_links([{**link, "relation_kind": "same"}], rows, entries)


def test_receipt_detects_changed_source():
    import hashlib
    import json

    content = {
        "status": "verified",
        "declaration_kind": "theorem",
        "origin_module": "A",
        "module": "A",
        "declaration": "x",
        "source_sha256": sha256("source"),
        "steps": [{"step": s, "exit_code": 0} for s in ("build", "replay", "kind", "statement", "axioms")],
        "axioms": [],
    }
    encoded = json.dumps(content, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    receipt = {"content": content, "content_digest": hashlib.sha256(encoded).hexdigest()}
    validate_receipt(receipt, "source", "A", "x")
    with pytest.raises(ValueError, match="source"):
        validate_receipt(receipt, "changed", "A", "x")
