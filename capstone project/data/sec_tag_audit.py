"""Inspect NVIDIA SEC companyfacts as of a cutoff; save compact, traceable results."""
import json
import os
from datetime import date
from pathlib import Path

import requests

URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK0001045810.json"
CUTOFF = "2026-11-30"
TAGS = ("PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets")


def main():
    identity = os.environ.get("SEC_USER_AGENT")
    if not identity or "@" not in identity:
        raise SystemExit("Set SEC_USER_AGENT to your name and contact email per SEC guidance.")
    response = requests.get(URL, headers={"User-Agent": identity}, timeout=60)
    response.raise_for_status()
    facts = response.json()["facts"]["us-gaap"]
    rows = {}
    for tag in TAGS:
        items = facts.get(tag, {}).get("units", {}).get("USD", [])
        eligible = []
        for f in items:
            if f.get("form") != "10-K" or f.get("fp") != "FY" or not f.get("start") or f.get("filed", "9999") > CUTOFF:
                continue
            try:
                days = (date.fromisoformat(f["end"]) - date.fromisoformat(f["start"])).days
            except (ValueError, KeyError):
                continue
            if 300 <= days <= 380:
                eligible.append({k: f.get(k) for k in ("start", "end", "val", "filed", "accn", "form", "fp")})
        rows[tag] = sorted(eligible, key=lambda x: (x["end"], x["filed"]))
    out = {"source": URL, "cutoff": CUTOFF, "retrieved_utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(), "units": "USD", "facts": rows}
    destination = Path(__file__).with_name("nvda_capex_tag_audit.json")
    destination.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    for tag, values in rows.items():
        print(tag, "annual rows:", len(values), "period ends:", sorted({v["end"] for v in values}))
    print("Saved", destination)


if __name__ == "__main__":
    main()
