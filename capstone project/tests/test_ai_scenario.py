import json
import unittest
from unittest.mock import patch

from ai_evidence_review import evidence_for_review
from ai_scenario import build_scenario_prompt, make_scenario_record, validate_scenario
from capstone_engine import integrated_decision, load_corporate_snapshot


class ScenarioTests(unittest.TestCase):
    def setUp(self):
        self.snapshot = load_corporate_snapshot()
        self.inputs = {"objective": .06, "base_reserve_floor": .10, "annual_cost": 0.0}
        self.evidence = evidence_for_review(self.snapshot, integrated_decision(self.snapshot, **self.inputs), .06, 0, "test-hash")
        self.prompt = build_scenario_prompt(self.evidence)
        self.proposal = {"concern": "The return hurdle may be sensitive.", "corporate_quote": "risk: heightened", "portfolio_quote": "effective BIL floor: 0.3", "parameter": "objective", "proposed_value": .09, "rationale": "Test a higher hurdle."}

    def record(self, disposition, value=None, reason="Checked the objective"):
        return make_scenario_record(self.snapshot, self.evidence, self.inputs, self.prompt, json.dumps(self.proposal), "test model", "manual", disposition, reason, value)

    def test_guard_rejects_invalid_numbers_unanchored_quotes_and_no_change(self):
        for field, value in [("proposed_value", True), ("proposed_value", float("nan")), ("proposed_value", .21), ("proposed_value", .06), ("parameter", "arbitrary"), ("portfolio_quote", "invented source")]:
            with self.subTest(field=field, value=value):
                raw = json.dumps({**self.proposal, field: value})
                self.assertTrue(validate_scenario(raw, self.evidence, self.inputs)[1])

    def test_accept_runs_and_can_become_infeasible(self):
        record = self.record("accept")
        self.assertIsNotNone(record["before"]["portfolio_result"])
        self.assertIsNone(record["after"]["portfolio_result"])
        self.assertEqual(record["after"]["system_recommendation"], "defer")
        self.assertEqual(record["after_inputs"]["objective"], .09)

    def test_modify_reject_and_missing_reason(self):
        modified = self.record("modify", .065)
        self.assertEqual(modified["after_inputs"]["objective"], .065)
        rejected = self.record("reject")
        self.assertIsNone(rejected["after"])
        self.assertIsNone(rejected["after_inputs"])
        with self.assertRaises(ValueError):
            self.record("accept", reason="")
        with self.assertRaises(ValueError):
            self.record("modify", .21)
        with self.assertRaises(ValueError):
            self.record("modify", .06)

    def test_unreviewed_proposal_does_not_run_scenario(self):
        with patch("ai_scenario.integrated_decision") as engine:
            with self.assertRaises(ValueError):
                self.record("Select")
            engine.assert_not_called()
