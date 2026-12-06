from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from sciproof.cli import evaluate

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "config" / "manifest.json"
DEMO = ROOT / "demo" / "submission"


class VerificationTests(unittest.TestCase):
    def test_archived_demo_passes_declared_checks(self) -> None:
        report = evaluate(MANIFEST, DEMO)
        self.assertEqual(report["status"], "PASS")
        self.assertGreaterEqual(len(report["checks"]), 20)
        self.assertTrue(all(item["status"] == "PASS" for item in report["checks"]))
        self.assertTrue(report["evidence_fingerprints"])

    def test_numerical_deviation_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "submission"
            shutil.copytree(DEMO, target)
            result_path = target / "results.json"
            result = json.loads(result_path.read_text(encoding="utf-8"))
            result["results"]["pressure_drop_Pa"] = 4.0
            result_path.write_text(json.dumps(result), encoding="utf-8")
            report = evaluate(MANIFEST, target)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("FAIL", {item["status"] for item in report["checks"]})

    def test_missing_logs_are_inconclusive(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "submission"
            target.mkdir()
            shutil.copy(DEMO / "results.json", target / "results.json")
            report = evaluate(MANIFEST, target)
            self.assertEqual(report["status"], "INCONCLUSIVE")
            self.assertIn("INCONCLUSIVE", {item["status"] for item in report["checks"]})

    def test_evidence_path_traversal_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            from sciproof.cli import check_rule
            response = check_rule(
                {"id": "unsafe", "type": "file_contains", "file": "../outside", "text": "x"},
                {}, Path(temp),
            )
            self.assertEqual(response["status"], "INCONCLUSIVE")
            self.assertIn("escapes", response["detail"])

    def test_empty_manifest_rules_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            manifest = Path(temp) / "manifest.json"
            manifest.write_text(json.dumps({"case_id": "empty", "rules": []}), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "at least one rule"):
                evaluate(manifest, Path(temp))


if __name__ == "__main__":
    unittest.main()
