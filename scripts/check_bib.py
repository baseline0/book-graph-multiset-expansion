"""Offline bibliography validator for book/references.bib and book/**/*.md citations."""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

_ENTRY_HEADER_RE = re.compile(r"@([A-Za-z]+)\s*\{\s*([^,\s{}]+)\s*,")
_FIELD_RE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_-]*)\s*=", re.MULTILINE)
# Match Typst-style citations like @key or [@key] while ignoring emails and fenced code.
_CITE_RE = re.compile(r"(?<![A-Za-z0-9_.])@([A-Za-z][A-Za-z0-9_-]*[0-9]{4}[A-Za-z0-9_-]*)")
_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)


@dataclass(frozen=True)
class BibReport:
    """Validation result for a bibliography file and book markdown sources."""

    entries: tuple[str, ...]
    duplicates: tuple[str, ...]
    missing_cited: tuple[str, ...]
    warnings: tuple[str, ...]

    @property
    def ok(self) -> bool:
        return not self.duplicates and not self.missing_cited


def parse_bib_entries(bib_text: str) -> tuple[list[tuple[str, set[str]]], list[str]]:
    """Parse @type{key, ...} blocks, checking balanced braces and duplicate keys."""
    entries: list[tuple[str, set[str]]] = []
    seen: set[str] = set()
    duplicates: list[str] = []

    idx = 0
    while True:
        match = _ENTRY_HEADER_RE.search(bib_text, idx)
        if match is None:
            break
        key = match.group(2)
        depth = 1
        pos = match.end()
        while pos < len(bib_text) and depth > 0:
            ch = bib_text[pos]
            if ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            pos += 1
        if depth != 0:
            raise ValueError(f"Unclosed BibTeX entry for key '{key}'")

        body = bib_text[match.end() : pos - 1]
        fields = {m.group(1).lower() for m in _FIELD_RE.finditer(body)}
        if key in seen:
            duplicates.append(key)
        seen.add(key)
        entries.append((key, fields))
        idx = pos

    return entries, duplicates


def find_cited_keys(book_dir: Path) -> set[str]:
    """Scan markdown files under ``book_dir`` for @authorYear... citations outside code fences."""
    cited: set[str] = set()
    for md_file in sorted(book_dir.rglob("*.md")):
        cleaned = _FENCE_RE.sub("", md_file.read_text(encoding="utf-8"))
        cited.update(_CITE_RE.findall(cleaned))
    return cited


def check_bibliography(book_dir: Path, bib_path: Path) -> BibReport:
    """Validate ``bib_path`` syntax, duplicates, missing cited keys, and locator/year warnings."""
    if not bib_path.exists():
        raise FileNotFoundError(f"Missing bibliography file: {bib_path}")

    entries, duplicates = parse_bib_entries(bib_path.read_text(encoding="utf-8"))
    entry_keys = {key for key, _ in entries}
    cited = find_cited_keys(book_dir)
    missing_cited = sorted(cited - entry_keys)

    warnings: list[str] = []
    for key, fields in entries:
        if "year" not in fields and "date" not in fields:
            warnings.append(f"{key}: missing year/date")
        if not (fields & {"doi", "eprint", "url", "isbn"}):
            warnings.append(f"{key}: missing doi/eprint/url/isbn")

    return BibReport(
        entries=tuple(key for key, _ in entries),
        duplicates=tuple(sorted(set(duplicates))),
        missing_cited=tuple(missing_cited),
        warnings=tuple(warnings),
    )


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    report = check_bibliography(root / "book", root / "book" / "references.bib")
    for w in report.warnings:
        print(f"WARN: {w}")
    if report.duplicates:
        print(f"ERROR: duplicate citation keys: {', '.join(report.duplicates)}", file=sys.stderr)
    if report.missing_cited:
        print(f"ERROR: missing cited keys: {', '.join(report.missing_cited)}", file=sys.stderr)
    if not report.ok:
        return 1
    print(f"check-bib OK: {len(report.entries)} entries, {len(report.warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
