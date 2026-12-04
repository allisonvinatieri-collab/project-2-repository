import hashlib
import json
import unittest
from pathlib import Path

import pandas as pd


class PriceRefreshTests(unittest.TestCase):
    def test_saved_prices_reconcile_to_raw_responses_and_hashes(self):
        root = Path(__file__).resolve().parents[1]
        metadata = json.loads((root / "data/price_refresh/metadata.json").read_text(encoding="utf-8"))
        path = root / "data/price_refresh/monthly_adjusted_prices.csv"
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), metadata["price_sha256"])
        saved = pd.read_csv(path, parse_dates=["Date"]).set_index("Date")
        self.assertEqual(len(saved), 61)
        periods = saved.index.to_period("M")
        self.assertTrue(periods.equals(pd.period_range(metadata["start_month"], metadata["end_month"], freq="M")))
        self.assertTrue(all(p < pd.Period(metadata["excluded_current_utc_month"], freq="M") for p in periods))
        for ticker, source in metadata["raw"].items():
            raw = (root / source["raw_file"]).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), source["sha256"])
            item = json.loads(raw)["chart"]["result"][0]
            months = pd.to_datetime(item["timestamp"], unit="s", utc=True).tz_convert(source["exchange_timezone"]).tz_localize(None).to_period("M")
            raw_values = pd.Series(item["indicators"]["adjclose"][0]["adjclose"], index=months)
            self.assertFalse(raw_values.index[raw_values.index.isin(periods)].has_duplicates)
            for date, value in saved[ticker].items():
                self.assertAlmostEqual(value, raw_values.loc[date.to_period("M")], places=7)


if __name__ == "__main__":
    unittest.main()
