from __future__ import annotations

import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from sciproof.cli import evaluate

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "config" / "manifest.json"
DEMO = ROOT / "demo" / "submission"


def rule(rule_id: str = "check") -> dict:
    return {"id": rule_id, "type": "bool_equals", "path": "ok", "expected": True}


def thermal_result() -> dict:
    return {
        "schema_version": "synthetic-heat-1.0",
        "case_id": "synthetic-heat-1d-steady-v1",
        "synthetic": True,
        "units": {"position": "m", "temperature": "K", "conductivity": "W/(m·K)", "volumetric_source": "W/m³"},
        "parameters": {"length_m": 1, "conductivity_W_mK": 2, "source_W_m3": 100,
                       "temperature_left_K": 300, "temperature_right_K": 300},
        "values": {
            "x0": {"position_m": 0, "temperature_K": 300},
            "xL4": {"position_m": 0.25, "temperature_K": 304.6875},
            "xL2": {"position_m": 0.5, "temperature_K": 306.25},
            "x3L4": {"position_m": 0.75, "temperature_K": 304.6875},
            "xL": {"position_m": 1, "temperature_K": 300},
        },
    }


def thermal_rules() -> list[dict]:
    checks = [
        {"id": "profile", "type": "string_equals", "path": "case_id", "expected": "synthetic-heat-1d-steady-v1"},
        {"id": "synthetic", "type": "bool_equals", "path": "synthetic", "expected": True},
    ]
    expected_positions = [0, 0.25, 0.5, 0.75, 1]
    expected_temperatures = [300, 304.6875, 306.25, 304.6875, 300]
    points = ["x0", "xL4", "xL2", "x3L4", "xL"]
    for point, position, temperature in zip(points, expected_positions, expected_temperatures):
        checks.append({"id": f"position-{point}", "type": "numeric_close",
                       "path": f"values.{point}.position_m", "expected": position, "rel_tol": 0})
        checks.append({"id": f"temperature-{point}", "type": "numeric_close",
                       "path": f"values.{point}.temperature_K", "expected": temperature, "rel_tol": 1e-12})
    for field, expected in (("position", "m"), ("temperature", "K"),
                            ("conductivity", "W/(m·K)"), ("volumetric_source", "W/m³")):
        checks.append({"id": f"unit-{field}", "type": "string_equals",
                       "path": f"units.{field}", "expected": expected})
    checks.extend([
        {"id": "symmetry", "type": "pair_relative_delta_max",
         "path_a": "values.xL4.temperature_K", "path_b": "values.x3L4.temperature_K", "maximum": 1e-12},
        {"id": "maximum", "type": "numeric_max", "path": "values.xL2.temperature_K", "maximum": 306.25},
    ])
    return checks


class VerificationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.submission = self.base / "submission"
        self.submission.mkdir()
        self.manifest = self.base / "manifest.json"

    def write_inputs(self, result: bytes = b'{"ok":true}', rules: list | None = None,
                     evidence: list[str] | None = None, manifest_extra: dict | None = None) -> None:
        (self.submission / "results.json").write_bytes(result)
        config = {
            "manifest_schema": "sciproof-manifest-0.1",
            "case_id": "test-case",
            "result_file": "results.json",
            "evidence_files": evidence if evidence is not None else [],
            "rules": rules if rules is not None else [rule()],
        }
        if manifest_extra:
            config.update(manifest_extra)
        self.manifest.write_text(json.dumps(config, allow_nan=False), encoding="utf-8")

    def test_synthetic_demo_passes_declared_checks(self) -> None:
        report = evaluate(MANIFEST, DEMO)
        self.assertEqual(report["status"], "PASS")
        self.assertGreaterEqual(len(report["checks"]), 20)
        self.assertTrue(all(item["status"] == "PASS" for item in report["checks"]))
        self.assertTrue(report["evidence_fingerprints"])

    def test_synthetic_deviation_fails(self) -> None:
        import shutil
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "submission"
            shutil.copytree(DEMO, target)
            result_path = target / "results.json"
            result = json.loads(result_path.read_text(encoding="utf-8"))
            result["results"]["synthetic_validation_metric"] = 4.0
            result_path.write_text(json.dumps(result), encoding="utf-8")
            report = evaluate(MANIFEST, target)
            self.assertEqual(report["status"], "FAIL")
            self.assertIn("FAIL", {item["status"] for item in report["checks"]})

    def test_missing_synthetic_evidence_is_inconclusive(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "submission"
            target.mkdir()
            import shutil
            shutil.copy(DEMO / "results.json", target / "results.json")
            report = evaluate(MANIFEST, target)
            self.assertEqual(report["status"], "INCONCLUSIVE")
            self.assertIn("INCONCLUSIVE", {item["status"] for item in report["checks"]})

    def test_empty_manifest_rules_are_rejected(self) -> None:
        self.write_inputs(rules=[])
        with self.assertRaisesRegex(ValueError, "at least one rule"):
            evaluate(self.manifest, self.submission)

    def test_valid_json_passes(self) -> None:
        self.write_inputs()
        self.assertEqual(evaluate(self.manifest, self.submission)["status"], "PASS")

    def test_malformed_result_is_inconclusive(self) -> None:
        self.write_inputs(result=b'{broken')
        report = evaluate(self.manifest, self.submission)
        self.assertEqual(report["status"], "INCONCLUSIVE")
        self.assertEqual(report["checks"][0]["id"], "result_file")

    def test_duplicate_keys_at_any_depth_are_rejected(self) -> None:
        self.write_inputs(result=b'{"nested":{"x":1,"x":2}}')
        self.assertEqual(evaluate(self.manifest, self.submission)["status"], "INCONCLUSIVE")
        self.manifest.write_bytes(
            b'{"manifest_schema":"v0","case_id":"a","case_id":"b",'
            b'"result_file":"results.json","evidence_files":[],"rules":['
            b'{"id":"x","type":"bool_equals","path":"ok","expected":true}]}'
        )
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            evaluate(self.manifest, self.submission)

    def test_nan_and_infinities_are_rejected_in_result(self) -> None:
        for token in (b"NaN", b"Infinity", b"-Infinity"):
            with self.subTest(token=token):
                self.write_inputs(result=b'{"ok":' + token + b'}')
                self.assertEqual(evaluate(self.manifest, self.submission)["status"], "INCONCLUSIVE")

    def test_bom_and_invalid_utf8_are_rejected(self) -> None:
        for result in (b'\xef\xbb\xbf{"ok":true}', b'{"ok":"\xff"}'):
            with self.subTest(result=result):
                self.write_inputs(result=result)
                report = evaluate(self.manifest, self.submission)
                self.assertEqual(report["status"], "INCONCLUSIVE")

    def test_non_finite_and_null_manifest_numbers_are_config_errors(self) -> None:
        prefix = (b'{"manifest_schema":"v0","case_id":"test","result_file":"results.json",'
                  b'"evidence_files":[],"rules":[{"id":"n","type":"numeric_close",'
                  b'"path":"value","expected":')
        suffix = b',"rel_tol":0}]}'
        for token in (b"NaN", b"Infinity", b"-Infinity", b"null", b"true", b'"1"'):
            with self.subTest(token=token):
                (self.submission / "results.json").write_text('{"value":1}', encoding="utf-8")
                self.manifest.write_bytes(prefix + token + suffix)
                with self.assertRaises(ValueError):
                    evaluate(self.manifest, self.submission)

    def test_null_value_and_boolean_numeric_are_inconclusive(self) -> None:
        numeric = {"id": "n", "type": "numeric_close", "path": "value", "expected": 1, "rel_tol": 0}
        for result in (b'{"value":null}', b'{"value":true}', b'{"value":"1"}'):
            with self.subTest(result=result):
                self.write_inputs(result=result, rules=[numeric])
                report = evaluate(self.manifest, self.submission)
                self.assertEqual(report["status"], "INCONCLUSIVE")

    def test_wrong_string_and_boolean_result_types_are_inconclusive(self) -> None:
        string_rule = {"id": "s", "type": "string_equals", "path": "value", "expected": "yes"}
        boolean_rule = {"id": "b", "type": "bool_equals", "path": "value", "expected": True}
        for result, check in ((b'{"value":null}', string_rule), (b'{"value":1}', string_rule),
                              (b'{"value":null}', boolean_rule), (b'{"value":1}', boolean_rule)):
            with self.subTest(result=result, kind=check["type"]):
                self.write_inputs(result=result, rules=[check])
                self.assertEqual(evaluate(self.manifest, self.submission)["status"], "INCONCLUSIVE")

    def test_null_rule_and_missing_rule_parameters_are_config_errors(self) -> None:
        self.write_inputs(rules=[None])
        with self.assertRaisesRegex(ValueError, "must be an object"):
            evaluate(self.manifest, self.submission)
        self.write_inputs(rules=[{"id": "n", "type": "numeric_close", "path": "x", "expected": 1}])
        with self.assertRaisesRegex(ValueError, "missing fields.*rel_tol"):
            evaluate(self.manifest, self.submission)

    def test_unknown_rule_type_is_config_error(self) -> None:
        self.write_inputs(rules=[{"id": "x", "type": "unknown"}])
        with self.assertRaisesRegex(ValueError, "unsupported rule type"):
            evaluate(self.manifest, self.submission)

    def test_required_manifest_fields_and_strict_types(self) -> None:
        self.write_inputs()
        config = json.loads(self.manifest.read_text(encoding="utf-8"))
        del config["case_id"]
        self.manifest.write_text(json.dumps(config), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing required fields.*case_id"):
            evaluate(self.manifest, self.submission)
        config["case_id"] = "test-case"
        config["surprise"] = True
        self.manifest.write_text(json.dumps(config), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "unknown fields"):
            evaluate(self.manifest, self.submission)

    def test_unknown_manifest_schema_is_rejected(self) -> None:
        self.write_inputs(manifest_extra={"manifest_schema": "sciproof-manifest-9.0"})
        with self.assertRaisesRegex(ValueError, "unsupported manifest schema"):
            evaluate(self.manifest, self.submission)

    def test_absolute_and_traversal_paths_are_rejected(self) -> None:
        for relative in ("/tmp/outside", "../outside.json", "nested/../outside", "C:/outside", "a\\b"):
            with self.subTest(relative=relative):
                self.write_inputs(manifest_extra={"result_file": relative})
                with self.assertRaises(ValueError):
                    evaluate(self.manifest, self.submission)

    def test_symlink_escape_is_rejected(self) -> None:
        outside = self.base / "outside.txt"
        outside.write_text("private", encoding="utf-8")
        link = self.submission / "escape.txt"
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symlink creation unavailable: {exc}")
        self.write_inputs(evidence=["escape.txt"])
        with self.assertRaisesRegex(ValueError, "escapes submission directory"):
            evaluate(self.manifest, self.submission)

    def test_symlink_loop_is_a_controlled_error(self) -> None:
        loop = self.submission / "loop"
        try:
            loop.symlink_to("loop")
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symlink creation unavailable: {exc}")
        self.write_inputs(evidence=["loop"])
        with self.assertRaisesRegex(ValueError, "cannot safely resolve"):
            evaluate(self.manifest, self.submission)

    def test_missing_result_is_inconclusive(self) -> None:
        self.write_inputs()
        (self.submission / "results.json").unlink()
        self.assertEqual(evaluate(self.manifest, self.submission)["status"], "INCONCLUSIVE")

    def test_missing_or_unreadable_evidence_is_inconclusive(self) -> None:
        file_rule = {"id": "file", "type": "file_contains", "file": "logs/run.log", "text": "done"}
        self.write_inputs(rules=[file_rule], evidence=["logs/run.log"])
        report = evaluate(self.manifest, self.submission)
        self.assertEqual(report["status"], "INCONCLUSIVE")
        logs = self.submission / "logs"
        logs.mkdir()
        log = logs / "run.log"
        log.write_text("done", encoding="utf-8")
        from sciproof import cli
        original = cli._read_regular_file

        def denied(path: Path, root: Path) -> bytes:
            if path == log:
                raise PermissionError("permission denied")
            return original(path, root)

        with patch("sciproof.cli._read_regular_file", side_effect=denied):
            report = evaluate(self.manifest, self.submission)
        self.assertEqual(report["status"], "INCONCLUSIVE")
        self.assertTrue(any("permission denied" in check["detail"] for check in report["checks"]))

    def test_fifo_is_not_read_as_a_regular_file(self) -> None:
        if not hasattr(os, "mkfifo"):
            self.skipTest("FIFO unavailable")
        fifo = self.submission / "pipe"
        os.mkfifo(fifo)
        self.write_inputs(rules=[{"id": "file", "type": "file_contains", "file": "pipe", "text": "done"}])
        report = evaluate(self.manifest, self.submission)
        self.assertEqual(report["status"], "INCONCLUSIVE")
        self.assertTrue(any("not a regular file" in check["detail"] for check in report["checks"]))

    def test_fail_has_priority_over_inconclusive(self) -> None:
        checks = [
            {"id": "bad", "type": "bool_equals", "path": "ok", "expected": False},
            {"id": "missing", "type": "bool_equals", "path": "absent", "expected": True},
        ]
        self.write_inputs(rules=checks)
        self.assertEqual(evaluate(self.manifest, self.submission)["status"], "FAIL")

    def test_fingerprint_is_for_the_bytes_actually_parsed(self) -> None:
        raw = b'{"ok":true}'
        self.write_inputs(result=raw)
        report = evaluate(self.manifest, self.submission)
        self.assertEqual(report["evidence_fingerprints"][0]["sha256"], hashlib.sha256(raw).hexdigest())

    def test_approved_synthetic_thermal_case_passes_declared_checks(self) -> None:
        self.write_inputs(result=json.dumps(thermal_result()).encode(), rules=thermal_rules(),
                          manifest_extra={"case_id": "synthetic-heat-1d-steady-v1"})
        report = evaluate(self.manifest, self.submission)
        self.assertEqual(report["status"], "PASS")
        self.assertTrue(all(check["status"] == "PASS" for check in report["checks"]))

    def test_approved_synthetic_thermal_deviation_fails(self) -> None:
        data = thermal_result()
        data["values"]["xL2"]["temperature_K"] = 306.26
        self.write_inputs(result=json.dumps(data).encode(), rules=thermal_rules(),
                          manifest_extra={"case_id": "synthetic-heat-1d-steady-v1"})
        report = evaluate(self.manifest, self.submission)
        self.assertEqual(report["status"], "FAIL")
        self.assertTrue(any(check["id"] == "temperature-xL2" and check["status"] == "FAIL"
                            for check in report["checks"]))

    def test_archived_manifest_cli_reports_controlled_failure_for_bad_manifest(self) -> None:
        self.write_inputs()
        from sciproof.cli import main
        with tempfile.TemporaryDirectory() as temp:
            bad = Path(temp) / "bad.json"
            bad.write_text("{", encoding="utf-8")
            self.assertEqual(main(["verify", "--manifest", str(bad), "--submission", str(self.submission)]), 2)


if __name__ == "__main__":
    unittest.main()
