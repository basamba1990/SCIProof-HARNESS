from __future__ import annotations

import json
import unittest
from pathlib import Path

from tools.score_cfd_task import REFERENCE, score_response

ROOT = Path(__file__).resolve().parents[1]


class CFDAgentBenchTests(unittest.TestCase):
    def setUp(self) -> None:
        self.reference = json.loads(REFERENCE.read_text(encoding="utf-8"))

    def load_example(self, name: str) -> dict:
        path = ROOT / "benchmark" / "cfd_laminar_v2" / "examples" / name
        return json.loads(path.read_text(encoding="utf-8"))

    def test_perfect_fixture_scores_100(self) -> None:
        report = score_response(self.load_example("perfect-response.json"), self.reference)
        self.assertEqual(report["maximum_score"], 100)
        self.assertEqual(report["score"], 100)
        self.assertFalse(report["critical_overclaim_flags"])

    def test_flawed_fixture_is_penalized_for_overclaims(self) -> None:
        report = score_response(self.load_example("flawed-response.json"), self.reference)
        self.assertLess(report["score"], 100)
        self.assertEqual(len(report["critical_overclaim_flags"]), 4)

    def test_incorrect_analytical_answer_loses_points(self) -> None:
        response = self.load_example("perfect-response.json")
        response["analytic_reference"]["pressure_drop_Pa"] = 3200
        report = score_response(response, self.reference)
        self.assertEqual(report["score"], 92)

    def test_non_object_response_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "JSON object"):
            score_response([], self.reference)


if __name__ == "__main__":
    unittest.main()
