import unittest

from forward_sensitivity import PGIM_BASE, EXPENSE_ASSUMPTION, run


class ForwardSensitivityTests(unittest.TestCase):
    def test_forward_proxy_arithmetic_and_feasibility(self):
        cases = run()
        expected = .65 * PGIM_BASE['BIL'] + .35 * PGIM_BASE['VT'] - EXPENSE_ASSUMPTION
        self.assertAlmostEqual(cases['candidate_proxy_arithmetic_net'], expected)
        # This upper bound applies to every weight satisfying the 30% BIL floor,
        # independently of the optimization's grid or covariance.
        maximum = .30 * PGIM_BASE['BIL'] + .70 * max(PGIM_BASE.values()) - EXPENSE_ASSUMPTION
        self.assertLess(maximum, .06)
        self.assertIsNone(cases['base_30_floor'])
        alternate = cases['base_10_floor']
        self.assertIsNotNone(alternate)
        self.assertGreaterEqual(alternate['return'], .06)
        self.assertGreaterEqual(alternate['reserve_weight'], .10)
        self.assertIsNone(cases['base_uniform_50bp_down_30_floor'])
        self.assertIsNone(cases['lower_marginal_geometric_30_floor'])


if __name__ == '__main__':
    unittest.main()
