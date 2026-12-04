"""Download documented Yahoo monthly adjusted prices, excluding current month."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

HERE = Path(__file__).resolve().parent
DATA = HERE / "data" / "price_refresh"
TICKERS = ("BIL", "IEF", "LQD", "VT")


def main():
    started = datetime.now(timezone.utc)
    # Conservative boundary: exclude the entire UTC calendar month containing retrieval.
    cutoff_month = pd.Period(started.strftime("%Y-%m"), freq="M")
    DATA.mkdir(parents=True, exist_ok=True)
    series = []
    files = {}
    for ticker in TICKERS:
        url = f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        response = requests.get(url, params={"range": "6y", "interval": "1mo", "events": "history"}, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
        response.raise_for_status()
        raw = response.content
        result = response.json()["chart"]["result"][0]
        timestamps = result["timestamp"]
        values = result["indicators"]["adjclose"][0]["adjclose"]
        zone = result["meta"].get("exchangeTimezoneName")
        if not zone or len(timestamps) != len(values):
            raise ValueError(f"Missing timezone or misaligned values: {ticker}")
        labels = pd.to_datetime(timestamps, unit="s", utc=True).tz_convert(zone).tz_localize(None).to_period("M")
        items = pd.Series(values, index=labels, name=ticker, dtype="float64")
        items = items.loc[items.index < cutoff_month]
        if items.index.has_duplicates or items.isna().any() or (items <= 0).any():
            raise ValueError(f"Duplicate month, missing value or invalid price: {ticker}")
        raw_path = DATA / f"{ticker}.json"
        raw_path.write_bytes(raw)
        files[ticker] = {"url": response.url, "currency": result["meta"].get("currency"), "exchange_timezone": zone,
                         "raw_file": str(raw_path.relative_to(HERE)).replace("\\", "/"), "sha256": hashlib.sha256(raw).hexdigest()}
        if files[ticker]["currency"] != "USD":
            raise ValueError(f"Unexpected currency: {ticker}")
        series.append(items)
    table = pd.concat(series, axis=1, join="inner").sort_index().tail(61)
    if len(table) != 61 or table.isna().any().any() or not table.index.equals(pd.period_range(table.index[0], table.index[-1], freq="M")):
        raise ValueError("Need 61 consecutive common complete months.")
    # Calendar month-end labels are period identifiers, not asserted traded closing dates.
    table.index = table.index.to_timestamp(how="end").normalize()
    table.index.name = "Date"
    path = DATA / "monthly_adjusted_prices.csv"
    table.to_csv(path, float_format="%.8f")
    metadata = {"retrieved_utc": started.isoformat(), "excluded_current_utc_month": str(cutoff_month),
                "start_month": str(table.index[0].to_period("M")), "end_month": str(table.index[-1].to_period("M")),
                "observations": len(table), "date_label": "calendar month-end period label; actual exchange close date not independently verified",
                "field": "Yahoo chart indicators.adjclose.adjclose", "raw": files,
                "price_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
    (DATA / "metadata.json").write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in metadata.items() if k != "raw"}, indent=2))


if __name__ == "__main__":
    main()
