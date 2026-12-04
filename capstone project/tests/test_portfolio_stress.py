import unittest
from portfolio_stress import stress_portfolio


class PortfolioStressTests(unittest.TestCase):
    def test_default_candidate_losses_and_invalid_weights(self):
        result = stress_portfolio({"BIL": 0.65, "IEF": 0.0, "LQD": 0.0, "VT": 0.35})
        self.assertAlmostEqual(result["Equity selloff"], -0.105)
        self.assertAlmostEqual(result["Stocks and bonds decline together"], -0.07)
        self.assertAlmostEqual(result["Broad risk-off with reserve loss"], -0.129)
        with self.assertRaises(ValueError):
            stress_portfolio({"BIL": 0.5, "IEF": 0, "LQD": 0, "VT": 0.2})


if __name__ == "__main__":
    unittest.main()
