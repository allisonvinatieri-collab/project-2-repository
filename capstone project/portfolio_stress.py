"""Static, illustrative sleeve shocks; these are not forecasts or backtests."""

SCENARIOS = {
    "Equity selloff": {"BIL": 0.00, "IEF": 0.03, "LQD": -0.05, "VT": -0.30},
    "Stocks and bonds decline together": {"BIL": 0.00, "IEF": -0.10, "LQD": -0.15, "VT": -0.20},
    "Broad risk-off with reserve loss": {"BIL": -0.01, "IEF": -0.05, "LQD": -0.20, "VT": -0.35},
}


def stress_portfolio(weights):
    if set(weights) != {"BIL", "IEF", "LQD", "VT"} or any(v < 0 for v in weights.values()) or abs(sum(weights.values()) - 1) > 1e-9:
        raise ValueError("Stress weights must be nonnegative and sum to one across the four sleeves.")
    return {name: sum(weights[ticker] * shock for ticker, shock in shocks.items()) for name, shocks in SCENARIOS.items()}


if __name__ == "__main__":
    import json
    from capstone_engine import integrated_decision, load_corporate_snapshot
    result = integrated_decision(load_corporate_snapshot())["portfolio_result"]
    if result is None:
        raise SystemExit("No candidate allocation to stress.")
    print(json.dumps({"weights": result["weights"], "scenario_sleeve_returns": SCENARIOS,
                      "portfolio_impacts": stress_portfolio(result["weights"])}, indent=2))
