"""Typer entry point for equation trace synchronization and literature imports."""

import hashlib
import json
from pathlib import Path

import typer
from math_trace.formula_records.builder import build_records_from_tex
from math_trace.formula_records.models import FormulaRecord, FormulaSource

from scripts.book_trace import (
    build_registry,
    render_json,
    render_report,
    safe_path,
    validate_links,
    validate_literature,
    validate_markers,
    validate_receipt,
)

app = typer.Typer(no_args_is_help=True)
ROOT = Path(__file__).resolve().parents[1]
TRACE = ROOT / "trace"


def read_source(name: str) -> str:
    path = (ROOT / safe_path(name)).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError(f"missing or out-of-repository source: {name}")
    return path.read_bytes().decode("utf-8")


def load_json(name: str):
    return json.loads(read_source(f"trace/{name}"))


def literature_rows() -> list[dict]:
    return [json.loads(line) for line in read_source("trace/literature.jsonl").splitlines() if line.strip()]


def make_record(latex, identifier, chapter, line, digest):
    # Keep the synchronization contract independent of optional symbolic parsers.
    return FormulaRecord(
        record_id=identifier,
        latex=latex,
        source=FormulaSource(paper_id="book-graph-multiset-expansion", file=chapter, line=line, source_sha256=digest),
    ).to_dict()


def outputs() -> dict[str, str]:
    entries = load_json("registry.json")
    chapters = {
        str(path.relative_to(ROOT)): read_source(str(path.relative_to(ROOT)))
        for path in sorted((ROOT / "book").rglob("*.md"))
    }
    validate_markers(chapters, entries)
    paths = {entry["chapter"] for entry in entries}
    paths.update(
        ref.partition(":")[0]
        for entry in entries
        for kind in ("python", "lean", "tests")
        for ref in entry.get(kind, [])
    )
    sources = {path: read_source(path) for path in sorted(paths)}
    data = build_registry(entries, sources, make_record)
    rows = literature_rows()
    validate_literature(rows, load_json("literature-seeds.json"))
    validate_links(load_json("literature-links.json"), rows, entries)
    by_id = {entry["id"]: entry for entry in entries}
    for binding in load_json("lean-bindings.json"):
        module = binding["module"]
        declaration = binding["declaration"]
        equation = by_id[binding["equation_id"]]
        module_path = "lean/" + module.replace(".", "/") + ".lean"
        symbol = declaration.removeprefix("BookProofs.")
        if f"{module_path}:{symbol}" not in equation.get("lean", []):
            raise ValueError("receipt has no matching equation binding")
        receipt = json.loads(read_source(binding["receipt"]))
        validate_receipt(receipt, read_source(module_path), module, declaration)
    return {"generated.json": render_json(data), "REPORT.md": render_report(data)}


def atomic_write(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(path)


@app.command()
def sync() -> None:
    """Refresh generated trace records and the review report."""
    for name, content in outputs().items():
        path = TRACE / name
        if not path.exists() or path.read_bytes() != content.encode():
            atomic_write(path, content)
            typer.echo(f"updated trace/{name}")


@app.command()
def check() -> None:
    """Fail if generated records or their source references have drifted."""
    stale = [
        name
        for name, content in outputs().items()
        if not (TRACE / name).exists() or (TRACE / name).read_bytes() != content.encode()
    ]
    if stale:
        typer.echo(f"Trace drift: {', '.join(stale)}. Run just trace-sync.", err=True)
        raise typer.Exit(1)
    typer.echo("Equation trace and literature metadata OK")


@app.command()
def report() -> None:
    """Print the current trace report."""
    typer.echo(outputs()["REPORT.md"], nl=False)


@app.command("import-tex")
def import_tex(
    source: Path = typer.Option(..., exists=True, dir_okay=False),
    locators: Path = typer.Option(..., exists=True, dir_okay=False),
    citation_key: str = typer.Option(...),
    licence: str = typer.Option(...),
    sha256_digest: str = typer.Option(..., "--sha256"),
) -> None:
    """Import an explicitly licensed, digest-pinned local TeX source."""
    seeds = load_json("literature-seeds.json")
    seed = next((s for s in seeds if s["citation_key"] == citation_key), None)
    if seed is None:
        raise typer.BadParameter("citation key must be registered in literature-seeds.json")
    if (
        seed.get("license_status") != "extractable_licensed"
        or seed.get("source_format") != "tex"
        or licence != seed.get("license_id")
        or sha256_digest != seed.get("sha256")
    ):
        raise typer.BadParameter("source must have a matching registered extractable TeX license and digest")
    if licence not in {"CC-BY-4.0", "CC0-1.0", "OWN"}:
        raise typer.BadParameter("unsupported licence")
    raw = source.read_bytes()
    if hashlib.sha256(raw).hexdigest() != sha256_digest:
        raise typer.BadParameter("source SHA-256 mismatch")
    records = build_records_from_tex(
        raw.decode("utf-8"),
        paper_id=citation_key,
        file=source.name,
        url=seed["source_url"],
        licence=licence,
        source_sha256=sha256_digest,
    )
    if not records:
        raise typer.BadParameter("no display formulas found")
    locator_map = json.loads(locators.read_text(encoding="utf-8"))
    imported = []
    for record in records:
        row = record.to_dict()
        row["locator"] = locator_map.get(str(record.source.line))
        imported.append(row)
    existing = [row for row in literature_rows() if row["source"]["paper_id"] != citation_key]
    validate_literature(existing + imported, seeds)
    merged = sorted(existing + imported, key=lambda row: row["record_id"])
    atomic_write(
        TRACE / "literature.jsonl",
        "".join(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n" for row in merged),
    )
    typer.echo(f"Imported {len(records)} candidate formulas for {citation_key}; review required.")


if __name__ == "__main__":
    app()
