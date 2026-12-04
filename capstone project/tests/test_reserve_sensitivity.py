import unittest
from reserve_sensitivity import run_sensitivity


class ReserveSensitivityTests(unittest.TestCase):
    def test_nonbinding_and_infeasible_cases(self):
        cases = run_sensitivity()["cases"]
        index = {(c["objective_net"], c["minimum_bil"], c["additional_annual_cost"]): c["result"] for c in cases}
        self.assertEqual(index[(0.06, 0.10, 0.0)]["weights"], index[(0.06, 0.30, 0.0)]["weights"])
        self.assertIsNotNone(index[(0.09, 0.10, 0.0)])
        self.assertIsNone(index[(0.09, 0.30, 0.0)])


if __name__ == "__main__":
    unittest.main()
