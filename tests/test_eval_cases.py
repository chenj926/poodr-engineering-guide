from __future__ import annotations

import json
import unittest
from pathlib import Path


REPOSITORY = Path(__file__).resolve().parents[1]


class EvalCaseTests(unittest.TestCase):
    def load_cases(self, name: str) -> list[dict[str, object]]:
        path = REPOSITORY / "evals" / name
        with path.open(encoding="utf-8") as stream:
            cases = json.load(stream)
        self.assertIsInstance(cases, list)
        return cases

    def test_trigger_cases_have_unique_ids_and_both_outcomes(self) -> None:
        cases = self.load_cases("trigger-cases.json")
        ids = [case["id"] for case in cases]
        outcomes = {case["expected_trigger"] for case in cases}

        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual({True, False}, outcomes)
        for case in cases:
            self.assertTrue(case["prompt"])
            self.assertTrue(case["reason"])

    def test_behavior_cases_define_positive_and_negative_rubrics(self) -> None:
        cases = self.load_cases("behavior-cases.json")
        ids = [case["id"] for case in cases]

        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            self.assertTrue(case["scenario"])
            self.assertTrue(case["expected_actions"])
            self.assertTrue(case["prohibited_actions"])

    def test_quick_routing_cases_cover_each_lane(self) -> None:
        cases = self.load_cases("quick-routing-cases.json")
        ids = [case["id"] for case in cases]
        routes = {case["expected_route"] for case in cases}

        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual({"quick", "engineering", "ordinary"}, routes)
        for case in cases:
            self.assertTrue(case["prompt"])
            self.assertTrue(case["reason"])

    def test_quick_behavior_cases_define_escalation_rubrics(self) -> None:
        cases = self.load_cases("quick-behavior-cases.json")
        ids = [case["id"] for case in cases]

        self.assertEqual(len(ids), len(set(ids)))
        for case in cases:
            self.assertTrue(case["scenario"])
            self.assertTrue(case["expected_actions"])
            self.assertTrue(case["prohibited_actions"])

    def test_skill_invocation_policies_keep_quick_explicit(self) -> None:
        quick_metadata = (
            REPOSITORY / "skills/poodr-quick/agents/openai.yaml"
        ).read_text(encoding="utf-8")
        engineering_metadata = (
            REPOSITORY / "skills/poodr-engineering/agents/openai.yaml"
        ).read_text(encoding="utf-8")

        self.assertIn("allow_implicit_invocation: false", quick_metadata)
        self.assertIn("allow_implicit_invocation: true", engineering_metadata)


if __name__ == "__main__":
    unittest.main()
