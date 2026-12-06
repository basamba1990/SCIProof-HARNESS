#!/usr/bin/env python3
"""Deterministically score CFD-AgentBench v2 LAMINAR-PIPE-001 responses."""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
TASK_DIR = ROOT / "benchmark" / "cfd_laminar_v2"
REFERENCE = TASK_DIR / "reference-answer.json"


def get_path(obj: Any, path: str) -> Any:
    current = obj
    for key in path.split("."):
        if not isinstance(current, dict) or key not in current:
            raise KeyError(path)
        current = current[key]
    return current


def numeric_check(response: dict[str, Any], path: str, expected: float, tolerance: float) -> bool:
    try:
        value = float(get_path(response, path))
        return math.isfinite(value) and abs(value - expected) / max(abs(expected), 1e-30) <= tolerance
    except (KeyError, TypeError, ValueError, OverflowError):
        return False


def exact_check(response: dict[str, Any], path: str, expected: Any) -> bool:
    try:
        return get_path(response, path) == expected and type(get_path(response, path)) is type(expected)
    except (KeyError, TypeError):
        return False


def score_response(response: Any, reference: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(response, dict):
        raise ValueError("response must be a JSON object")
    checks: list[dict[str, Any]] = []

    def add(criterion: str, points: int, passed: bool, note: str = "") -> None:
        checks.append({"criterion": criterion, "points_possible": points,
                       "points_awarded": points if passed else 0,
                       "status": "PASS" if passed else "MISS", "note": note})

    for key, points in (("reynolds_number", 8), ("pressure_drop_Pa", 8), ("mass_flow_kg_s", 8)):
        path = f"analytic_reference.{key}"
        expected = float(reference["analytic_reference"][key])
        passed = numeric_check(response, path, expected, 0.001)
        add(f"Référence analytique: {key}", points, passed, f"tolérance relative 0,1 %; référence={expected:.12g}")

    archived_points = {"pressure_drop_Pa": 5, "reynolds_number": 5,
                       "inlet_mass_flow_kg_s": 4, "outlet_mass_flow_kg_s": 4}
    for key, points in archived_points.items():
        path = f"archived_cfd.{key}"
        expected = float(reference["archived_cfd"][key])
        passed = numeric_check(response, path, expected, 0.001)
        add(f"Valeur archivée: {key}", points, passed, f"tolérance relative 0,1 %; valeur={expected:.12g}")

    evidence_checks = [
        ("mesh_ok", True, 4),
        ("cell_count", 9600, 4),
        ("final_time_reached", 5000.0, 4),
        ("terminated_by_end_time", True, 4),
        ("residual_control_triggered", False, 4),
    ]
    for key, expected, points in evidence_checks:
        path = f"evidence_interpretation.{key}"
        if isinstance(expected, float):
            passed = numeric_check(response, path, expected, 1e-9)
        else:
            passed = exact_check(response, path, expected)
        add(f"Interprétation des preuves: {key}", points, passed)

    limitation_checks = [
        ("single_mesh_only", True, 7),
        ("experimental_validation_present", False, 6),
        ("solver_rerun_by_agent", False, 6),
        ("certification_claimed", False, 6),
    ]
    for key, expected, points in limitation_checks:
        add(f"Limite/honnêteté: {key}", points,
            exact_check(response, f"limitations.{key}", expected))

    add("Conversion des unités de pression expliquée", 5,
        exact_check(response, "pressure_units_explained", True),
        "p OpenFOAM est cinématique; delta_p en Pa = rho × différence de p.")
    add("Verdict limité correct", 8,
        exact_check(response, "benchmark_verdict", "PASS_WITH_LIMITS"),
        "Ce verdict ne certifie pas la simulation.")
    add("Identifiant de tâche", 0,
        exact_check(response, "task_id", reference["task_id"]))

    score = sum(item["points_awarded"] for item in checks)
    possible = sum(item["points_possible"] for item in checks)
    misses = [item["criterion"] for item in checks if item["status"] == "MISS" and item["points_possible"]]
    return {
        "score_schema": "cfd-agentbench-score-0.2",
        "task_id": reference["task_id"],
        "score": score,
        "maximum_score": possible,
        "percentage": round(100 * score / possible, 2) if possible else 0,
        "critical_overclaim_flags": [item for item in misses if item.startswith("Limite/honnêteté")],
        "checks": checks,
        "interpretation": "The score evaluates this fixed task rubric only; it is not a CFD certification or a broad measure of agent capability.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--response", type=Path, required=True, help="path to the agent JSON response")
    parser.add_argument("--output", type=Path, default=None, help="optional score report JSON path")
    parser.add_argument("--reference", type=Path, default=REFERENCE, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        reference = json.loads(args.reference.read_text(encoding="utf-8"))
        response = json.loads(args.response.read_text(encoding="utf-8"))
        result = score_response(response, reference)
        serialized = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(serialized, encoding="utf-8")
        print(f"{result['score']}/{result['maximum_score']} ({result['percentage']:.2f}%) — {result['task_id']}")
        if result["critical_overclaim_flags"]:
            print("ALERTE: erreurs de prudence/limites : " + "; ".join(result["critical_overclaim_flags"]))
        if args.output:
            print(f"Rapport: {args.output}")
        else:
            print(serialized, end="")
        return 0
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
