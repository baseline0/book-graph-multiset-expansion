"""Unit tests for scripts/check_bib.py."""

from __future__ import annotations

from pathlib import Path

import pytest

from scripts.check_bib import check_bibliography


def test_check_bibliography_passes_on_valid_entries_and_citations(tmp_path: Path) -> None:
    book = tmp_path / "book"
    book.mkdir()
    (book / "01.md").write_text("See @courcelle1990graph for HRG.", encoding="utf-8")
    bib = book / "references.bib"
    bib.write_text(
        "@article{courcelle1990graph,\n  author = {Courcelle, Bruno},\n  year = {1990},\n  doi = {10.1016/0890-5401(90)90043-H}\n}\n",
        encoding="utf-8",
    )
    report = check_bibliography(book, bib)
    assert report.ok
    assert report.entries == ("courcelle1990graph",)
    assert report.warnings == ()


def test_check_bibliography_flags_duplicate_keys_and_missing_citations(tmp_path: Path) -> None:
    book = tmp_path / "book"
    book.mkdir()
    (book / "01.md").write_text("Missing @ehrig2006fundamentals here.", encoding="utf-8")
    bib = book / "references.bib"
    bib.write_text(
        "@article{dup2020key,\n  year = {2020}\n}\n@article{dup2020key,\n  year = {2020}\n}\n",
        encoding="utf-8",
    )
    report = check_bibliography(book, bib)
    assert not report.ok
    assert report.duplicates == ("dup2020key",)
    assert report.missing_cited == ("ehrig2006fundamentals",)
    assert len(report.warnings) == 2


def test_check_bibliography_raises_on_unclosed_entry(tmp_path: Path) -> None:
    book = tmp_path / "book"
    book.mkdir()
    bib = book / "references.bib"
    bib.write_text("@article{broken2020,\n  year = {2020}\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Unclosed BibTeX entry"):
        check_bibliography(book, bib)
