"""Integration checks using the pinned math-trace environment."""

import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from typer.testing import CliRunner

from scripts import trace_cli


class TraceCliTests(unittest.TestCase):
    def test_sync_check_detects_drift(self):
        with (
            tempfile.TemporaryDirectory() as directory,
            patch.object(trace_cli, "TRACE", Path(directory)),
            patch.object(trace_cli, "outputs", return_value={"generated.json": "{}\n"}),
        ):
            runner = CliRunner()
            self.assertEqual(runner.invoke(trace_cli.app, ["check"]).exit_code, 1)
            self.assertEqual(runner.invoke(trace_cli.app, ["sync"]).exit_code, 0)
            self.assertEqual(runner.invoke(trace_cli.app, ["check"]).exit_code, 0)
            (Path(directory) / "generated.json").write_text("stale")
            self.assertEqual(runner.invoke(trace_cli.app, ["check"]).exit_code, 1)

    def test_import_checks_digest_and_records_provenance(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "fixture.tex"
            source.write_text(r"\[x=y\]", encoding="utf-8")
            target = root / "literature.jsonl"
            target.write_text("", encoding="utf-8")
            digest = hashlib.sha256(source.read_bytes()).hexdigest()
            seeds = [
                {
                    "citation_key": "fixture",
                    "doi": "10.example/fixture",
                    "license_status": "extractable_licensed",
                    "license_id": "OWN",
                    "source_format": "tex",
                    "sha256": digest,
                    "source_url": "https://example.org/fixture",
                }
            ]
            locators = root / "locators.json"
            locators.write_text(json.dumps({"1": {"section": "1", "definition_or_theorem_no": "Definition 1"}}))
            args = [
                "import-tex",
                "--source",
                str(source),
                "--locators",
                str(locators),
                "--citation-key",
                "fixture",
                "--licence",
                "OWN",
            ]
            with (
                patch.object(trace_cli, "TRACE", root),
                patch.object(trace_cli, "load_json", return_value=seeds),
                patch.object(
                    trace_cli,
                    "literature_rows",
                    side_effect=lambda: [json.loads(line) for line in target.read_text().splitlines()],
                ),
            ):
                runner = CliRunner()
                self.assertNotEqual(runner.invoke(trace_cli.app, [*args, "--sha256", "0" * 64]).exit_code, 0)
                self.assertEqual(target.read_text(), "")
                result = runner.invoke(trace_cli.app, [*args, "--sha256", digest])
                self.assertEqual(result.exit_code, 0, result.output)
                row = json.loads(target.read_text())
                self.assertEqual(row["source"]["source_sha256"], digest)
                self.assertEqual(row["source"]["licence"], "OWN")
                self.assertEqual(row["latex"], r"\[x=y\]")


if __name__ == "__main__":
    unittest.main()
