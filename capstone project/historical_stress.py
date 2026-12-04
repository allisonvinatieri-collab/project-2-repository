"""In-sample historical rolling-window illustration, not a strategy backtest."""
import json
from pathlib import Path

import pandas as pd
from capstone_engine import integrated_decision, load_corporate_snapshot

HERE = Path(__file__).resolve().parent


def rolling_12_months(prices, weights):
    frame = prices.copy()
    frame["Date"] = pd.to_datetime(frame["Date"])
    frame = frame.set_index("Date")
    returns = frame[list(weights)].pct_change().dropna()
    portfolio = returns.mul(pd.Series(weights), axis=1).sum(axis=1)
    windows = (1 + portfolio).rolling(12).apply(lambda x: x.prod(), raw=True).dropna() - 1
    if windows.empty:
        raise ValueError("Need at least 13 price observations.")
    end = windows.idxmin()
    end_position = frame.index.get_loc(end)
    return {"worst_12_month_return": float(windows.loc[end]),
            "start_period_label": frame.index[end_position - 12].date().isoformat(),
            "end_period_label": end.date().isoformat(), "number_of_windows": len(windows),
            "method": "fixed target weights rebalanced monthly, no costs; in-sample weights selected on the full sample"}


if __name__ == "__main__":
    candidate = integrated_decision(load_corporate_snapshot())["portfolio_result"]
    if candidate is None:
        raise SystemExit("No candidate allocation to analyze.")
    prices = pd.read_csv(HERE / "data/price_refresh/monthly_adjusted_prices.csv")
    print(json.dumps({"weights": candidate["weights"], **rolling_12_months(prices, candidate["weights"])}, indent=2))
