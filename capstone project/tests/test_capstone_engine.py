import unittest
from pathlib import Path

from capstone_engine import (
    HEIGHTENED_RESERVE_FLOOR,
    corporate_risk_status,
    integrated_decision,
    load_corporate_snapshot,
    reserve_floor_from_corporate_risk,
    baseline_comparison,
    allocation_change_triggers_review,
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

    def test_twenty_point_review_boundary(self):
        self.assertTrue(allocation_change_triggers_review({"VT": .30}, {"VT": .10}))
        self.assertFalse(allocation_change_triggers_review({"VT": .30}, {"VT": .1001}))
        with self.assertRaises(ValueError):
            allocation_change_triggers_review({"VT": .30}, {"BIL": .10})

    def test_multiple_windows_and_review_trigger(self):
        import pandas as pd
        from window_sensitivity import window_results
        prices = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "price_refresh" / "monthly_adjusted_prices.csv")
        results = window_results(prices)
        self.assertEqual(set(results), {24, 36, 48, 60})
        self.assertEqual(results[60]["weights"]["VT"], .35)
        self.assertEqual(results[36]["weights"]["VT"], .15)
        self.assertTrue(allocation_change_triggers_review(results[60]["weights"], results[36]["weights"]))
        self.assertFalse(allocation_change_triggers_review(results[60]["weights"], results[24]["weights"]))

    def test_no_feasible_mix_blocks_allocation(self):
        decision = integrated_decision(load_corporate_snapshot(), objective=0.50)
        self.assertIsNone(decision["portfolio_result"])
        self.assertEqual(decision["system_recommendation"], "defer")
        self.assertIn("no mix", decision["action_recommendation"])

    def test_reported_return_matches_independent_price_arithmetic(self):
        import csv
        prices = Path(__file__).resolve().parents[1] / "data" / "price_refresh" / "monthly_adjusted_prices.csv"
        with prices.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        result = integrated_decision(load_corporate_snapshot())["portfolio_result"]
        total = 0.0
        for ticker, weight in result["weights"].items():
            monthly = [float(b[ticker]) / float(a[ticker]) - 1 for a, b in zip(rows, rows[1:])]
            total += weight * sum(monthly) / len(monthly) * 12
        self.assertAlmostEqual(result["net_return"], total, places=12)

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
