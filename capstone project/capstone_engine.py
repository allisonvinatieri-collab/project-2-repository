"""Integrated corporate-risk gate and portfolio-allocation decision engine."""

from __future__ import annotations

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
from Lab_15_portfolio import estimates_from_prices, lowest_risk_mix
from lab_14_portfolio import covariance_matrix, equal_weight_weights, inverse_volatility_weights, expected_return, portfolio_volatility


BASE_RESERVE_FLOOR = 0.10
HEIGHTENED_RESERVE_FLOOR = 0.30
DEFAULT_OBJECTIVE = 0.06


def baseline_comparison(prices_path: Path, objective: float, reserve_floor: float, annual_cost: float = 0.0) -> dict:
    """Evaluate two unconstrained reference portfolios using the same sample and costs."""
    sleeves, correlation = estimates_from_prices(prices_path)
    if any(value['volatility'] <= 0 for value in sleeves.values()):
        raise ValueError('Inverse-volatility baseline requires positive sleeve volatility.')
    covariance = covariance_matrix(sleeves, correlation)
    references = {'Equal weight': equal_weight_weights(sleeves), 'Inverse volatility': inverse_volatility_weights(sleeves)}
    results = {}
    for label, weights in references.items():
        net = expected_return(weights, sleeves) - annual_cost
        results[label] = {'weights': weights, 'net_return': net,
                          'volatility': portfolio_volatility(weights, covariance),
                          'reserve_weight': weights['BIL'],
                          'meets_objective': net >= objective,
                          'meets_reserve': weights['BIL'] >= reserve_floor}
    return results


def load_corporate_snapshot(path: Path | None = None) -> dict:
    """Load the controlled corporate input used by the integration rule."""
    snapshot_path = path or HERE / "data" / "corporate_snapshot_v2.json"
    return json.loads(snapshot_path.read_text(encoding="utf-8"))


def corporate_risk_status(snapshot: dict) -> str:
    """Classify an explicit panel fail as heightened corporate downside risk."""
    panel = snapshot.get("verdicts")
    required = {"Buffett", "Graham", "Burry"}
    if not isinstance(panel, dict) or set(panel) != required or any(
        not isinstance(value, str) or value.strip().lower() not in {"pass", "watch", "fail"}
        for value in panel.values()
    ):
        raise ValueError("Corporate panel is incomplete or contains an unknown verdict; defer the decision until verified.")
    verdicts = {value.strip().lower() for value in panel.values()}
    if "fail" in verdicts:
        return "heightened"
    if "watch" in verdicts:
        return "review"
    return "normal"


def reserve_floor_from_corporate_risk(snapshot: dict, base_floor: float = BASE_RESERVE_FLOOR) -> float:
    """Pass the corporate-risk classification into the investment mandate."""
    if not 0 <= base_floor <= 1:
        raise ValueError("base_floor must be between zero and one.")
    return max(base_floor, HEIGHTENED_RESERVE_FLOOR) if corporate_risk_status(snapshot) == "heightened" else base_floor


def allocation_search(prices_path: Path, objective: float, reserve_floor: float, annual_cost: float = 0.0) -> dict | None:
    """Run the reused Project 2 constrained-search engine."""
    import pandas as pd

    prices = pd.read_csv(prices_path)
    sleeves, correlation = estimates_from_prices(prices)
    result = lowest_risk_mix(sleeves, correlation, objective + annual_cost, {"BIL"}, reserve_floor)
    if result is None:
        return None
    return {**result, "gross_return": result["return"], "net_return": result["return"] - annual_cost}


def allocation_change_triggers_review(first: dict, second: dict, threshold: float = 0.20) -> bool:
    """Apply the proposed sleeve-change rule with tolerance for floating-point rounding."""
    import math
    if set(first) != set(second):
        raise ValueError("Allocation sleeves must match.")
    return any(abs(first[name] - second[name]) > threshold or
               math.isclose(abs(first[name] - second[name]), threshold, rel_tol=0, abs_tol=1e-10)
               for name in first)


def integrated_decision(
    snapshot: dict,
    prices_path: Path = HERE / "data" / "price_refresh" / "monthly_adjusted_prices.csv",
    objective: float = DEFAULT_OBJECTIVE,
    base_reserve_floor: float = BASE_RESERVE_FLOOR,
    annual_cost: float = 0.0,
) -> dict:
    """Return the two-part committee decision with traceable component inputs."""
    risk = corporate_risk_status(snapshot)
    effective_floor = reserve_floor_from_corporate_risk(snapshot, base_reserve_floor)
    result = allocation_search(prices_path, objective, effective_floor, annual_cost)
    if result is None:
        action = "Do not authorize an allocation; no mix meets the integrated mandate."
        system_verdict = "defer"
    elif risk == "heightened":
        action = "Hold any allocation at pilot status and resolve the corporate fail before capital deployment."
        system_verdict = "defer"
    elif risk == "review":
        action = "Use the allocation only for paper review while the corporate watch item is resolved."
        system_verdict = "defer"
    else:
        action = "Use the allocation for paper review only until the sources and reserve rule are independently validated."
        system_verdict = "defer"
    return {
        "corporate_risk": risk,
        "base_reserve_floor": base_reserve_floor,
        "effective_reserve_floor": effective_floor,
        "portfolio_result": result,
        "action_recommendation": action,
        "system_recommendation": system_verdict,
    }
