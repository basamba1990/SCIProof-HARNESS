#!/usr/bin/env python3
"""Small, vendor-neutral checker for declared scientific-agent evidence.

This program checks submitted JSON values and evidence-file markers. It does not
run a solver, prove who produced a file, or certify scientific correctness.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Any


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def value_at(data: Any, dotted_path: str) -> Any:
    value = data
    for part in dotted_path.split("."):
        if isinstance(value, dict) and part in value:
            value = value[part]
        else:
            raise KeyError(f"missing JSON path: {dotted_path}")
    return value


def safe_file(root: Path, relative: str) -> Path:
    candidate = (root / relative).resolve()
    base = root.resolve()
    if candidate != base and base not in candidate.parents:
        raise ValueError(f"evidence path escapes submission directory: {relative}")
    return candidate


def check_rule(rule: dict[str, Any], result: Any, submission: Path) -> dict[str, Any]:
    rule_id = str(rule.get("id", "unnamed"))
    kind = rule.get("type")
    try:
        if kind == "string_equals":
            actual = value_at(result, rule["path"])
            ok = actual == rule["expected"]
            detail = f"{rule['path']} = {actual!r}; expected {rule['expected']!r}"
        elif kind == "bool_equals":
            actual = value_at(result, rule["path"])
            ok = type(actual) is bool and actual is rule["expected"]
            detail = f"{rule['path']} = {actual!r}; expected {rule['expected']!r}"
        elif kind == "numeric_close":
            actual = float(value_at(result, rule["path"]))
            expected = float(rule["expected"])
            tolerance = float(rule.get("rel_tol", 0.0))
            ok = math.isfinite(actual) and math.isfinite(expected) and tolerance >= 0
            relative_error = abs(actual - expected) / max(abs(expected), 1e-30)
            ok = ok and relative_error <= tolerance
            detail = (f"{rule['path']} = {actual:.12g}; expected {expected:.12g}; "
                      f"relative error {relative_error:.4%}, limit {tolerance:.4%}")
        elif kind == "numeric_max":
            actual = float(value_at(result, rule["path"]))
            maximum = float(rule["maximum"])
            ok = math.isfinite(actual) and actual <= maximum
            detail = f"{rule['path']} = {actual:.12g}; maximum {maximum:.12g}"
        elif kind == "pair_relative_delta_max":
            left = float(value_at(result, rule["path_a"]))
            right = float(value_at(result, rule["path_b"]))
            limit = float(rule["maximum"])
            delta = abs(left - right) / max(abs(left), abs(right), 1e-30)
            ok = math.isfinite(left) and math.isfinite(right) and delta <= limit
            detail = f"relative difference {delta:.4%}; maximum {limit:.4%}"
        elif kind == "file_contains":
            path = safe_file(submission, rule["file"])
            if not path.is_file() or path.stat().st_size == 0:
                return {"id": rule_id, "status": "INCONCLUSIVE", "detail": f"missing or empty evidence file: {rule['file']}"}
            text = path.read_text(encoding="utf-8", errors="replace")
            marker = str(rule["text"])
            ok = marker in text
            detail = f"{rule['file']} contains {marker!r}" if ok else f"marker {marker!r} absent from {rule['file']}"
        else:
            raise ValueError(f"unsupported rule type: {kind!r}")
        return {"id": rule_id, "status": "PASS" if ok else "FAIL", "detail": detail}
    except (KeyError, TypeError, ValueError, OverflowError) as exc:
        return {"id": rule_id, "status": "INCONCLUSIVE", "detail": str(exc)}


def evaluate(manifest_path: Path, submission: Path) -> dict[str, Any]:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(manifest, dict):
        raise ValueError("manifest must be a JSON object")
    rules = manifest.get("rules")
    if not isinstance(rules, list) or not rules:
        raise ValueError("manifest must declare at least one rule")
    submission = submission.resolve()
    result_path = safe_file(submission, manifest.get("result_file", "results.json"))
    try:
        result = json.loads(result_path.read_text(encoding="utf-8"))
        parse_issue = None
    except (OSError, json.JSONDecodeError) as exc:
        result = None
        parse_issue = str(exc)

    if parse_issue:
        checks = [{"id": "result_file", "status": "INCONCLUSIVE", "detail": parse_issue}]
    else:
        checks = [check_rule(rule, result, submission) for rule in rules]

    statuses = {check["status"] for check in checks}
    status = "FAIL" if "FAIL" in statuses else "INCONCLUSIVE" if "INCONCLUSIVE" in statuses else "PASS"
    evidence = []
    if result_path.is_file():
        evidence.append({"path": str(result_path.relative_to(submission)), "sha256": sha256(result_path)})
    for item in manifest.get("evidence_files", []):
        path = safe_file(submission, item)
        if path.is_file():
            evidence.append({"path": str(path.relative_to(submission)), "sha256": sha256(path)})
    return {
        "report_schema": "sciproof-report-0.1",
        "case_id": manifest.get("case_id", "unspecified"),
        "status": status,
        "checks": checks,
        "evidence_fingerprints": evidence,
        "interpretation": "PASS means declared checks passed for these files only; provenance is not authenticated and no solver was run.",
        "manifest_sha256": sha256(manifest_path),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="sciproof", description="Check declared scientific-agent evidence.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    verify = subparsers.add_parser("verify", help="verify a submission directory against a JSON manifest")
    verify.add_argument("--manifest", type=Path, required=True)
    verify.add_argument("--submission", type=Path, required=True)
    verify.add_argument("--output", type=Path, default=None, help="report JSON path (default: submission/evaluation-report.json)")
    args = parser.parse_args(argv)
    try:
        report = evaluate(args.manifest, args.submission)
        output = args.output or (args.submission / "evaluation-report.json")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"{report['status']}: {report['case_id']} — {sum(c['status'] == 'PASS' for c in report['checks'])}/{len(report['checks'])} checks passed")
        print(f"Report: {output}")
        print(report["interpretation"])
        return 0 if report["status"] == "PASS" else 1
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
