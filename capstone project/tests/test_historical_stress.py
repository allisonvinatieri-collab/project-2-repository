import unittest
import pandas as pd
from historical_stress import rolling_12_months


class HistoricalStressTests(unittest.TestCase):
    def test_compounds_monthly_rebalanced_returns(self):
        dates = pd.date_range("2020-01-31", periods=13, freq="ME")
        prices = pd.DataFrame({"Date": dates, "A": [100 * (1.01 ** i) for i in range(13)], "B": [100] * 13})
        result = rolling_12_months(prices, {"A": 0.5, "B": 0.5})
        self.assertEqual(result["number_of_windows"], 1)
        self.assertAlmostEqual(result["worst_12_month_return"], 1.005 ** 12 - 1)
