"""Reproduce the memo's overlapping historical-window comparisons."""
import json
from pathlib import Path

import pandas as pd

from Lab_15_portfolio import estimates_from_prices, lowest_risk_mix
from capstone_engine import allocation_change_triggers_review

HERE = Path(__file__).resolve().parent


def window_results(prices, objective=0.06, floor=0.30, windows=(24, 36, 48, 60)):
    results = {}
    for months in windows:
        if len(prices) < months + 1:
            raise ValueError(f"Need {months + 1} price observations for {months} returns.")
        sleeves, correlations = estimates_from_prices(prices.tail(months + 1))
        results[months] = lowest_risk_mix(sleeves, correlations, objective, {"BIL"}, floor)
    return results


if __name__ == "__main__":
    prices = pd.read_csv(HERE / "data" / "price_refresh" / "monthly_adjusted_prices.csv")
    results = window_results(prices)
    full = results[60]
    for months, result in results.items():
        if result is not None and full is not None:
            result["review_trigger"] = allocation_change_triggers_review(full["weights"], result["weights"])
    print(json.dumps(results, indent=2))
