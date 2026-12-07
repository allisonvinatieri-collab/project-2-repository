import unittest
from pathlib import Path

from capstone_engine import (
    HEIGHTENED_RESERVE_FLOOR,
    corporate_risk_status,
    integrated_decision,
    load_corporate_snapshot,
    reserve_floor_from_corporate_risk,
    baseline_comparison,
)


class CapstoneIntegrationTests(unittest.TestCase):
    def test_baselines_use_same_prices_cost_and_constraints(self):
        prices = Path(__file__).resolve().parents[1] / 'data' / 'price_refresh' / 'monthly_adjusted_prices.csv'
        cases = baseline_comparison(prices, .06, .30, .005)
        equal = cases['Equal weight']
        self.assertAlmostEqual(sum(equal['weights'].values()), 1.0)
        self.assertAlmostEqual(equal['reserve_weight'], .25)
        self.assertFalse(equal['meets_reserve'])
        without_cost = baseline_comparison(prices, .06, .30, 0)
        self.assertAlmostEqual(without_cost['Equal weight']['net_return'] - equal['net_return'], .005)
        self.assertAlmostEqual(sum(cases['Inverse volatility']['weights'].values()), 1.0)

    def test_corporate_fail_changes_shared_investment_input(self):
        snapshot = load_corporate_snapshot()
        self.assertEqual(corporate_risk_status(snapshot), "heightened")
        self.assertEqual(reserve_floor_from_corporate_risk(snapshot, 0.10), HEIGHTENED_RESERVE_FLOOR)

    def test_integrated_result_defers_when_corporate_component_fails(self):
        decision = integrated_decision(load_corporate_snapshot())
        self.assertEqual(decision["system_recommendation"], "defer")
        self.assertEqual(decision["effective_reserve_floor"], 0.30)
        self.assertIsNotNone(decision["portfolio_result"])

    def test_missing_or_unknown_corporate_verdict_blocks_decision(self):
        snapshot = load_corporate_snapshot()
        snapshot["verdicts"].pop("Burry")
        with self.assertRaisesRegex(ValueError, "incomplete or contains an unknown"):
            integrated_decision(snapshot)

    def test_all_pass_cannot_approve_unvalidated_system(self):
        snapshot = load_corporate_snapshot()
        snapshot["verdicts"] = {name: "pass" for name in snapshot["verdicts"]}
        decision = integrated_decision(snapshot)
        self.assertEqual(decision["system_recommendation"], "defer")
        self.assertIn("paper review", decision["action_recommendation"])
        snapshot["verdicts"]["Burry"] = "not known"
        with self.assertRaisesRegex(ValueError, "incomplete or contains an unknown"):
            integrated_decision(snapshot)

    def test_reconstructed_snapshot_keeps_same_decision_as_original(self):
        original = load_corporate_snapshot(Path(__file__).resolve().parents[1] / "data" / "corporate_snapshot.json")
        revised = load_corporate_snapshot()
        self.assertEqual(original["verdicts"]["Buffett"], "watch")
        self.assertEqual(revised["verdicts"]["Buffett"], "pass")
        self.assertEqual(integrated_decision(original), integrated_decision(revised))


if __name__ == "__main__":
    unittest.main()
