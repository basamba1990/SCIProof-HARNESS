#!/usr/bin/env python3
"""Small, vendor-neutral checker for declared scientific-agent evidence.

The checker evaluates only explicitly declared rules. It does not run a solver,
prove who produced a file, or certify scientific correctness.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import stat
import sys
from pathlib import Path
from typing import Any


class InputJSONError(ValueError):
    """A JSON input is malformed or uses a non-standard JSON value."""


class ManifestError(ValueError):
    """A manifest does not satisfy the supported local contract."""


RULE_FIELDS: dict[str, tuple[set[str], set[str]]] = {
    "string_equals": ({"id", "type", "path", "expected"}, set()),
    "bool_equals": ({"id", "type", "path", "expected"}, set()),
    "numeric_close": ({"id", "type", "path", "expected", "rel_tol"}, set()),
    "numeric_max": ({"id", "type", "path", "maximum"}, set()),
    "pair_relative_delta_max": ({"id", "type", "path_a", "path_b", "maximum"}, set()),
    "file_contains": ({"id", "type", "file", "text"}, set()),
}
MANIFEST_FIELDS = {"manifest_schema", "case_id", "description", "result_file", "evidence_files", "rules"}
SUPPORTED_MANIFEST_SCHEMAS = {"sciproof-manifest-0.1"}
SEGMENT_RE = re.compile(r"^[A-Za-z0-9_.-]+$")
JSON_PATH_PART_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise InputJSONError(f"duplicate JSON object key: {key!r}")
        result[key] = value
    return result


def _reject_constant(value: str) -> None:
    raise InputJSONError(f"non-standard JSON numeric constant is not allowed: {value}")


def _decode_json(raw: bytes, label: str) -> Any:
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise InputJSONError(f"{label} is not valid UTF-8: {exc}") from exc
    if text.startswith("\ufeff"):
        raise InputJSONError(f"{label} must not contain a UTF-8 BOM")
    try:
        return json.loads(text, object_pairs_hook=_unique_object, parse_constant=_reject_constant)
    except (json.JSONDecodeError, RecursionError) as exc:
        raise InputJSONError(f"{label} is not valid JSON: {exc}") from exc


def _is_number(value: Any) -> bool:
    return type(value) in (int, float)


def _finite_number(value: Any, label: str) -> float:
    if not _is_number(value):
        raise ValueError(f"{label} must be a JSON number (booleans and strings are not accepted)")
    try:
        number = float(value)
    except (OverflowError, ValueError) as exc:
        raise ValueError(f"{label} is outside the supported finite numeric range") from exc
    if not math.isfinite(number):
        raise ValueError(f"{label} must be finite")
    return number


def _validate_file_path(relative: Any, label: str) -> str:
    if not isinstance(relative, str) or not relative:
        raise ManifestError(f"{label} must be a non-empty relative file path")
    if "\\" in relative or "\x00" in relative or relative.startswith("/") or re.match(r"^[A-Za-z]:", relative):
        raise ManifestError(f"{label} must be a relative POSIX path: {relative!r}")
    parts = relative.split("/")
    if any(part in ("", ".", "..") or not SEGMENT_RE.fullmatch(part) for part in parts):
        raise ManifestError(f"{label} contains an empty, dot, traversal, or disallowed path segment: {relative!r}")
    return relative


def safe_file(root: Path, relative: str) -> Path:
    """Resolve a declared path and reject lexical escapes and symlink escapes.

    This checks the resolved path immediately before use. It does not claim to
    eliminate every filesystem race between resolution and opening.
    """
    _validate_file_path(relative, "file path")
    try:
        base = root.resolve()
        candidate = (base / relative).resolve()
    except (OSError, RuntimeError) as exc:
        raise ValueError(f"cannot safely resolve evidence path: {relative}") from exc
    try:
        candidate.relative_to(base)
    except ValueError as exc:
        raise ValueError(f"evidence path escapes submission directory: {relative}") from exc
    if candidate == base:
        raise ValueError(f"evidence path does not identify a file: {relative}")
    return candidate


def _read_regular_file(path: Path, root: Path) -> bytes:
    """Read a confined regular file without following path-component symlinks."""
    try:
        base = root.resolve()
        resolved = path.resolve()
    except (OSError, RuntimeError) as exc:
        raise OSError(f"cannot safely resolve file: {path}") from exc
    try:
        relative_parts = resolved.relative_to(base).parts
    except ValueError as exc:
        raise OSError(f"file escapes submission directory: {path}") from exc
    if not relative_parts:
        raise OSError(f"not a regular file: {path}")

    directory_flags = os.O_RDONLY | getattr(os, "O_DIRECTORY", 0) | getattr(os, "O_NOFOLLOW", 0)
    file_flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_NOFOLLOW", 0)
    if os.open not in os.supports_dir_fd:
        file_fd = os.open(resolved, file_flags)
        try:
            if not stat.S_ISREG(os.fstat(file_fd).st_mode):
                raise OSError(f"not a regular file: {path}")
            with os.fdopen(file_fd, "rb") as stream:
                file_fd = -1
                return stream.read()
        finally:
            if file_fd >= 0:
                os.close(file_fd)
    directory_fd = os.open(base, directory_flags)
    opened_directories = [directory_fd]
    file_fd = -1
    try:
        for component in relative_parts[:-1]:
            directory_fd = os.open(component, directory_flags, dir_fd=directory_fd)
            opened_directories.append(directory_fd)
        file_fd = os.open(relative_parts[-1], file_flags, dir_fd=directory_fd)
        if not stat.S_ISREG(os.fstat(file_fd).st_mode):
            raise OSError(f"not a regular file: {path}")
        with os.fdopen(file_fd, "rb") as stream:
            file_fd = -1
            return stream.read()
    finally:
        if file_fd >= 0:
            os.close(file_fd)
        for descriptor in reversed(opened_directories):
            os.close(descriptor)


def _validate_json_path(value: Any, label: str) -> None:
    if not isinstance(value, str) or not value or any(
        not JSON_PATH_PART_RE.fullmatch(part) for part in value.split(".")
    ):
        raise ManifestError(f"{label} must be a dotted path of JSON object keys")


def _validate_manifest(manifest: Any) -> dict[str, Any]:
    if not isinstance(manifest, dict):
        raise ManifestError("manifest must be a JSON object")
    missing = {"manifest_schema", "case_id", "result_file", "evidence_files", "rules"} - manifest.keys()
    if missing:
        raise ManifestError(f"manifest is missing required fields: {', '.join(sorted(missing))}")
    unknown = manifest.keys() - MANIFEST_FIELDS
    if unknown:
        raise ManifestError(f"manifest contains unknown fields: {', '.join(sorted(unknown))}")
    for field in ("manifest_schema", "case_id"):
        if not isinstance(manifest[field], str) or not manifest[field].strip():
            raise ManifestError(f"manifest field {field!r} must be a non-empty string")
    if manifest["manifest_schema"] not in SUPPORTED_MANIFEST_SCHEMAS:
        raise ManifestError(f"unsupported manifest schema: {manifest['manifest_schema']!r}")
    if "description" in manifest and not isinstance(manifest["description"], str):
        raise ManifestError("manifest field 'description' must be a string when present")
    _validate_file_path(manifest["result_file"], "result_file")
    evidence = manifest["evidence_files"]
    if not isinstance(evidence, list) or any(not isinstance(item, str) for item in evidence):
        raise ManifestError("evidence_files must be an array of relative file paths")
    validated_evidence = [_validate_file_path(item, "evidence_files entry") for item in evidence]
    if len(set(validated_evidence)) != len(validated_evidence):
        raise ManifestError("evidence_files must not contain duplicate paths")
    rules = manifest["rules"]
    if not isinstance(rules, list) or not rules:
        raise ManifestError("manifest must declare at least one rule")
    seen_ids: set[str] = set()
    for index, rule in enumerate(rules):
        prefix = f"rules[{index}]"
        if not isinstance(rule, dict):
            raise ManifestError(f"{prefix} must be an object")
        kind = rule.get("type")
        if not isinstance(kind, str) or kind not in RULE_FIELDS:
            raise ManifestError(f"{prefix} has unsupported rule type: {kind!r}")
        required, optional = RULE_FIELDS[kind]
        missing_rule = required - rule.keys()
        unknown_rule = rule.keys() - (required | optional)
        if missing_rule:
            raise ManifestError(f"{prefix} ({kind}) is missing fields: {', '.join(sorted(missing_rule))}")
        if unknown_rule:
            raise ManifestError(f"{prefix} ({kind}) has unknown fields: {', '.join(sorted(unknown_rule))}")
        rule_id = rule["id"]
        if not isinstance(rule_id, str) or not rule_id.strip():
            raise ManifestError(f"{prefix}.id must be a non-empty string")
        if rule_id in seen_ids:
            raise ManifestError(f"duplicate rule id: {rule_id!r}")
        seen_ids.add(rule_id)
        if kind in {"string_equals", "bool_equals", "numeric_close", "numeric_max"}:
            _validate_json_path(rule["path"], f"{prefix}.path")
        elif kind == "pair_relative_delta_max":
            _validate_json_path(rule["path_a"], f"{prefix}.path_a")
            _validate_json_path(rule["path_b"], f"{prefix}.path_b")
        elif kind == "file_contains":
            _validate_file_path(rule["file"], f"{prefix}.file")
            if not isinstance(rule["text"], str) or not rule["text"]:
                raise ManifestError(f"{prefix}.text must be a non-empty string")
        if kind == "string_equals" and (not isinstance(rule["expected"], str) or not rule["expected"]):
            raise ManifestError(f"{prefix}.expected must be a non-empty string")
        if kind == "bool_equals" and type(rule["expected"]) is not bool:
            raise ManifestError(f"{prefix}.expected must be a boolean")
        if kind == "numeric_close":
            _finite_number(rule["expected"], f"{prefix}.expected")
            tolerance = _finite_number(rule["rel_tol"], f"{prefix}.rel_tol")
            if tolerance < 0:
                raise ManifestError(f"{prefix}.rel_tol must be non-negative")
        if kind == "numeric_max":
            _finite_number(rule["maximum"], f"{prefix}.maximum")
        if kind == "pair_relative_delta_max":
            maximum = _finite_number(rule["maximum"], f"{prefix}.maximum")
            if maximum < 0:
                raise ManifestError(f"{prefix}.maximum must be non-negative")
    return manifest


def value_at(data: Any, dotted_path: str) -> Any:
    value = data
    for part in dotted_path.split("."):
        if isinstance(value, dict) and part in value:
            value = value[part]
        else:
            raise KeyError(f"missing JSON path: {dotted_path}")
    return value


def _check_rule(rule: dict[str, Any], result: Any, submission: Path,
                file_cache: dict[Path, bytes] | None = None) -> dict[str, Any]:
    rule_id = rule.get("id", "unnamed")
    kind = rule.get("type")
    try:
        if kind == "string_equals":
            actual = value_at(result, rule["path"])
            if not isinstance(actual, str):
                raise ValueError(f"{rule['path']} must be a string")
            ok = actual == rule["expected"]
            detail = f"{rule['path']} = {actual!r}; expected {rule['expected']!r}"
        elif kind == "bool_equals":
            actual = value_at(result, rule["path"])
            if type(actual) is not bool:
                raise ValueError(f"{rule['path']} must be a boolean")
            ok = actual is rule["expected"]
            detail = f"{rule['path']} = {actual!r}; expected {rule['expected']!r}"
        elif kind == "numeric_close":
            actual = _finite_number(value_at(result, rule["path"]), rule["path"])
            expected = _finite_number(rule["expected"], "expected")
            tolerance = _finite_number(rule["rel_tol"], "rel_tol")
            relative_error = abs(actual - expected) / max(abs(expected), 1e-30)
            ok = tolerance >= 0 and relative_error <= tolerance
            detail = (f"{rule['path']} = {actual:.12g}; expected {expected:.12g}; "
                      f"relative error {relative_error:.12g}; limit {tolerance:.12g}")
        elif kind == "numeric_max":
            actual = _finite_number(value_at(result, rule["path"]), rule["path"])
            maximum = _finite_number(rule["maximum"], "maximum")
            ok = actual <= maximum
            detail = f"{rule['path']} = {actual:.12g}; maximum {maximum:.12g}"
        elif kind == "pair_relative_delta_max":
            left = _finite_number(value_at(result, rule["path_a"]), rule["path_a"])
            right = _finite_number(value_at(result, rule["path_b"]), rule["path_b"])
            limit = _finite_number(rule["maximum"], "maximum")
            delta = abs(left - right) / max(abs(left), abs(right), 1e-30)
            ok = limit >= 0 and delta <= limit
            detail = f"relative difference {delta:.12g}; maximum {limit:.12g}"
        elif kind == "file_contains":
            path = safe_file(submission, rule["file"])
            if file_cache is not None and path in file_cache:
                raw = file_cache[path]
            else:
                raw = _read_regular_file(path, submission)
                if file_cache is not None:
                    file_cache[path] = raw
            if not raw:
                return {"id": rule_id, "status": "INCONCLUSIVE", "detail": f"empty evidence file: {rule['file']}"}
            try:
                text = raw.decode("utf-8", errors="strict")
            except UnicodeDecodeError as exc:
                raise ValueError(f"evidence file is not valid UTF-8: {rule['file']}") from exc
            marker = rule["text"]
            ok = marker in text
            detail = f"{rule['file']} contains {marker!r}" if ok else f"marker {marker!r} absent from {rule['file']}"
        else:
            raise ValueError(f"unsupported rule type: {kind!r}")
        return {"id": rule_id, "status": "PASS" if ok else "FAIL", "detail": detail}
    except (KeyError, OSError, UnicodeError, TypeError, ValueError, OverflowError, RecursionError) as exc:
        return {"id": rule_id, "status": "INCONCLUSIVE", "detail": str(exc)}


def check_rule(rule: dict[str, Any], result: Any, submission: Path) -> dict[str, Any]:
    """Evaluate one declared rule; malformed/unavailable result data is inconclusive."""
    if not isinstance(rule, dict):
        return {"id": "unnamed", "status": "INCONCLUSIVE", "detail": "rule must be an object"}
    return _check_rule(rule, result, submission)


def evaluate(manifest_path: Path, submission: Path) -> dict[str, Any]:
    manifest_raw = manifest_path.read_bytes()
    manifest = _validate_manifest(_decode_json(manifest_raw, "manifest"))
    try:
        submission = submission.resolve()
    except (OSError, RuntimeError) as exc:
        raise ManifestError(f"cannot resolve submission directory: {exc}") from exc
    try:
        result_path = safe_file(submission, manifest["result_file"])
        for relative in manifest["evidence_files"]:
            safe_file(submission, relative)
        for rule in manifest["rules"]:
            if rule["type"] == "file_contains":
                safe_file(submission, rule["file"])
    except (OSError, ValueError) as exc:
        raise ManifestError(f"invalid declared file path: {exc}") from exc

    file_cache: dict[Path, bytes] = {}
    checks: list[dict[str, Any]] = []
    try:
        result_raw = _read_regular_file(result_path, submission)
        file_cache[result_path] = result_raw
        result = _decode_json(result_raw, "result")
        if not isinstance(result, dict):
            raise InputJSONError("result must be a JSON object")
    except (OSError, InputJSONError, ValueError, RecursionError, RuntimeError) as exc:
        result = None
        checks.append({"id": "result_file", "status": "INCONCLUSIVE", "detail": str(exc)})

    if result is not None:
        checks.extend(_check_rule(rule, result, submission, file_cache) for rule in manifest["rules"])

    fingerprints: list[dict[str, str]] = []
    for relative in [manifest["result_file"], *manifest["evidence_files"]]:
        try:
            path = safe_file(submission, relative)
            if path not in file_cache:
                file_cache[path] = _read_regular_file(path, submission)
            fingerprints.append({"path": path.relative_to(submission).as_posix(),
                                 "sha256": hashlib.sha256(file_cache[path]).hexdigest()})
        except (OSError, ValueError) as exc:
            if relative != manifest["result_file"] or not any(c["id"] == "result_file" for c in checks):
                checks.append({"id": f"file:{relative}", "status": "INCONCLUSIVE", "detail": str(exc)})

    statuses = {check["status"] for check in checks}
    status = "FAIL" if "FAIL" in statuses else "INCONCLUSIVE" if "INCONCLUSIVE" in statuses else "PASS"
    return {
        "report_schema": "sciproof-report-0.1",
        "case_id": manifest["case_id"],
        "status": status,
        "checks": checks,
        "evidence_fingerprints": fingerprints,
        "interpretation": "PASS means declared checks passed for these files only; provenance is not authenticated and no solver was run.",
        "manifest_sha256": hashlib.sha256(manifest_raw).hexdigest(),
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
        output.write_text(json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8")
        print(f"{report['status']}: {report['case_id']} — {sum(c['status'] == 'PASS' for c in report['checks'])}/{len(report['checks'])} checks passed")
        print(f"Report: {output}")
        print(report["interpretation"])
        return 0 if report["status"] == "PASS" else 1
    except (OSError, InputJSONError, ManifestError, json.JSONDecodeError, KeyError, TypeError, ValueError, RecursionError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
