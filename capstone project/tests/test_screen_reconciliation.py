import unittest
from screen_reconciliation import reconcile, select_capex_per_year


class ScreenReconciliationTests(unittest.TestCase):
    def test_fallback_is_selected_for_each_missing_year(self):
        facts = {"PaymentsToAcquirePropertyPlantAndEquipment": [{"end": "2022", "filed": "2023", "accn": "a", "val": 1}],
                 "PaymentsToAcquireProductiveAssets": [{"end": "2023", "filed": "2024", "accn": "b", "val": 2}]}
        selected = select_capex_per_year(facts, ["2022", "2023"])
        self.assertEqual(selected["2022"]["val"], 1)
        self.assertEqual(selected["2023"]["val"], 2)

    def test_preserved_sec_audit_reconstructs_buffett_pass(self):
        result = reconcile()
        self.assertEqual(result["buffett_verdict"], "pass")
        self.assertTrue(all(result["checks"].values()))
        self.assertEqual([row["owner_earnings_millions"] for row in result["rows"]], [8132, 3808, 27021, 60853, 96676])


if __name__ == "__main__":
    unittest.main()
