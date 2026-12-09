"""Illustrative 10-year capital-market assumptions, not an investment recommendation."""
import json
from pathlib import Path

from Lab_15_portfolio import estimates_from_prices, lowest_risk_mix

HERE = Path(__file__).resolve().parent
# PGIM Q4 2026, as of 2026-09-30; cash is a geometric proxy because
# PGIM does not provide its arithmetic cash estimate. Other values are arithmetic.
PGIM_BASE = {"BIL": .0303, "IEF": .0573, "LQD": .0668, "VT": .0739}
PGIM_LOW_GEOMETRIC = {"BIL": .0303, "IEF": .0499, "LQD": .0529, "VT": -.0031}
EXPENSE_ASSUMPTION = .002  # hypothetical total all-in annual drag, not additive to fund fees


def search_case(sleeves, corr, returns, objective=.06, floor=.30, expense=EXPENSE_ASSUMPTION):
    proxy = {name: {**data, "return": returns[name] - expense} for name, data in sleeves.items()}
    return lowest_risk_mix(proxy, corr, objective, {"BIL"}, floor)


def run():
    sleeves, corr = estimates_from_prices(HERE / "data/price_refresh/monthly_adjusted_prices.csv")
    base = search_case(sleeves, corr, PGIM_BASE)
    alternative = search_case(sleeves, corr, PGIM_BASE, floor=.10)
    stressed = {key: value - .005 for key, value in PGIM_BASE.items()}
    low = search_case(sleeves, corr, PGIM_LOW_GEOMETRIC)
    weights = {"BIL": .65, "IEF": 0., "LQD": 0., "VT": .35}
    candidate = sum(weights[k] * (PGIM_BASE[k] - EXPENSE_ASSUMPTION) for k in weights)
    return {"candidate_proxy_arithmetic_net": candidate,
            "base_30_floor": base, "base_10_floor": alternative,
            "base_uniform_50bp_down_30_floor": search_case(sleeves, corr, stressed),
            "lower_marginal_geometric_30_floor": low}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
