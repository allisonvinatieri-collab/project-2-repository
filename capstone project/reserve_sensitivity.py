"""Reproduce post-hoc reserve sensitivity; not the locked changed-input test."""

import hashlib
import json
from pathlib import Path

from capstone_engine import allocation_search

HERE = Path(__file__).resolve().parent
PRICES = HERE / "data" / "price_refresh" / "monthly_adjusted_prices.csv"


def run_sensitivity():
    cases = []
    for objective, cost in ((0.06, 0.0), (0.08, 0.0), (0.09, 0.0), (0.10, 0.0), (0.06, 0.005)):
        for floor in (0.10, 0.30):
            result = allocation_search(PRICES, objective, floor, cost)
            cases.append({"objective_net": objective, "additional_annual_cost": cost, "minimum_bil": floor, "result": result})
    cases.append({"objective_net": 0.06, "additional_annual_cost": 0.0, "minimum_bil": 0.75,
                  "result": allocation_search(PRICES, 0.06, 0.75, 0.0)})
    return {"price_file": str(PRICES.relative_to(HERE)).replace("\\", "/"), "sha256": hashlib.sha256(PRICES.read_bytes()).hexdigest(),
            "price_labels": "2021-11 through 2026-11; calendar month-end labels, final UTC retrieval month excluded",
            "method": "long-only minimum-volatility allocation in 5 percentage point steps; historical monthly mean x 12 and sample standard deviation x sqrt(12)",
            "cases": cases}


if __name__ == "__main__":
    import sys
    output = json.dumps(run_sensitivity(), indent=2) + "\n"
    if sys.argv[1:] == ["--write"]:
        (HERE / "data" / "reserve_sensitivity_results.json").write_text(output, encoding="utf-8")
    else:
        print(output, end="")
