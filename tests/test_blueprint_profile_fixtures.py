"""Unit tests for the research-only synthetic Blueprint profile fixture runner."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from scripts.check_blueprint_profile_fixtures import (
    SUITE_PATH,
    materialize_case,
    run_suite,
    validate_fixture,
)


class BlueprintProfileFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.suite = json.loads(SUITE_PATH.read_text(encoding="utf-8"))

    def test_fixture_inventory_is_complete_and_synthetic(self):
        self.assertFalse(self.suite["normative"])
        self.assertFalse(self.suite["canonical_records"])
        self.assertEqual(
            [f"PF-{number:03d}" for number in range(1, 15)],
            [case["id"] for case in self.suite["cases"]],
        )

    def test_all_fixture_expectations_and_rule_diagnostics(self):
        results = run_suite(self.suite)
        failed = [result for result in results if not result["passed"]]
        self.assertEqual([], failed, msg=json.dumps(failed, indent=2))

    def test_positive_fixture_passes_without_mutating_baseline(self):
        baseline_before = json.dumps(self.suite["baseline"], sort_keys=True)
        case = next(item for item in self.suite["cases"] if item["id"] == "PF-001")
        result = validate_fixture(materialize_case(self.suite, case))
        self.assertEqual({"status": "pass", "rule_ids": []}, result)
        self.assertEqual(baseline_before, json.dumps(self.suite["baseline"], sort_keys=True))

    def test_dependency_failures_are_blockers_not_candidate_errors(self):
        for fixture_id, rule_id in (("PF-013", "DEP-001"), ("PF-014", "DEP-002")):
            case = next(item for item in self.suite["cases"] if item["id"] == fixture_id)
            result = validate_fixture(materialize_case(self.suite, case))
            self.assertEqual("block", result["status"])
            self.assertEqual([rule_id], result["rule_ids"])


if __name__ == "__main__":
    unittest.main()
