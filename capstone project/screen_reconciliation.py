"""Reconstruct the Buffett checks using recorded filing values and SEC tag audit."""
import json
from pathlib import Path

AUDIT = Path(__file__).parent / "data" / "nvda_capex_tag_audit.json"
PREFERRED_TAGS = ("PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets")
# USD millions, fiscal-year end. Sources and limitations in step-2 evidence.
ANNUAL = {
    "2022-01-30": (9752, 26612, 9108),
    "2023-01-29": (4368, 22101, 5641),
    "2024-01-28": (29760, 42978, 28090),
    "2025-01-26": (72880, 79327, 64089),
    "2026-01-25": (120067, 157293, 102718),
}


def select_capex_per_year(facts, ends):
    """Choose the first available preferred tag per year, then latest filing."""
    selected = {}
    for end in ends:
        for tag in PREFERRED_TAGS:
            matches = [x for x in facts.get(tag, []) if x["end"] == end]
            if matches:
                fact = max(matches, key=lambda x: (x["filed"], x["accn"]))
                selected[end] = {**fact, "tag": tag}
                break
    return selected


def reconcile(audit_path=AUDIT):
    audit = json.loads(Path(audit_path).read_text(encoding="utf-8"))
    facts = audit["facts"]
    if any(f["filed"] > audit["cutoff"] for entries in facts.values() for f in entries):
        raise ValueError("Audit includes a filing after the cutoff.")
    capex = select_capex_per_year(facts, ANNUAL)
    if set(capex) != set(ANNUAL):
        raise ValueError("Capital spending missing for at least one fiscal year.")
    rows = []
    for end, (income, equity, cashflow) in ANNUAL.items():
        item = capex[end]
        rows.append({"end": end, "roe": income / equity, "owner_earnings_millions": cashflow - item["val"] / 1_000_000, "capex_tag": item["tag"], "filed": item["filed"], "accession": item["accn"]})
    checks = {"roe_all_at_least_15_percent": all(r["roe"] >= .15 for r in rows),
              "owner_earnings_all_positive": all(r["owner_earnings_millions"] > 0 for r in rows),
              "owner_earnings_grew": rows[-1]["owner_earnings_millions"] > rows[0]["owner_earnings_millions"]}
    return {"cutoff": audit["cutoff"], "rows": rows, "checks": checks, "buffett_verdict": "pass" if all(checks.values()) else "fail"}


if __name__ == "__main__":
    print(json.dumps(reconcile(), indent=2))
