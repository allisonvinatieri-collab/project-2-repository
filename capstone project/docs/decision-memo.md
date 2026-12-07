# Decision Memo — Integrated Financial Analysis System

**AI announcement:** OpenAI Codex assisted with code, research and documentation; Purdue GenAI Studio generated explanations and an evidence challenge. I am responsible for reviewing the analysis and owning the decision. **Education, not investment advice.**

**To:** Investment committee  
**From:** Allison Vinatieri, lead analyst  
**Date:** December 7, 2026
**Status:** Classroom decision-support prototype; decision use deferred.

## Decision and committee ask

**Portfolio action:** Retain the candidate allocation for paper review only; do not deploy capital until the corporate screen and portfolio mandate are independently reviewed. **System decision:** defer approval for decision use. I ask the committee to authorize continued research and validation, not capital deployment.

The default historical search produced **65% BIL and 35% VT**, with no IEF or LQD. It is a single candidate from a constrained historical search, not an approved allocation range or a forecast. Before a range can be recommended, the committee needs an explicit risk budget, validated scenarios and a justified reserve rule.

## Evidence and integration

The reconstructed NVIDIA panel has an information cutoff of **November 30, 2026**: Buffett pass, Graham pass and Burry fail. The Burry cash-flow rule requires operating cash flow at least equal to net income in every tested year. In fiscal 2026, NVIDIA reported $102.718 billion of operating cash flow and $120.067 billion of net income, so that particular rule fails. This is a rule-based finding, not proof of distress. The Buffett pass was reconstructed using a date-bounded SEC tag audit; the earlier snapshot's watch result and original-run uncertainty remain documented. [Source: NVIDIA annual report](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000038/a2026-annualxreportxwebxfi.pdf); see `step-2-evidence-and-interface.md` for the calculations.

The corporate verdict enters the investment component through an experimental rule: any screen fail raises the default minimum BIL reserve from **10% to 30%**. With a 6% annualized historical-return objective and zero additional annual cost, the search returned the allocation above, an estimated **6.10% historical net return** and **5.28% annualized volatility**. Yahoo adjusted-price observations cover November 2021–November 2026 and were retrieved December 4, 2026; calendar month-end values are labels, and later vendor adjustments may be present. These historical estimates are not promised future returns; see `visible-output.md` and `price-data-card.md`.

## Sensitivity, risks and conditions

Using the same refreshed price sample, annualization and zero additional cost, an equal-weight reference has a 3.15% historical net return, 7.50% volatility and 25% BIL: it misses both the 6% objective and 30% effective floor. An inverse-volatility reference has a 3.49% return, 1.30% volatility and 87.87% BIL: it meets the floor but misses the objective. The 65% BIL / 35% VT candidate meets both modeled constraints, with higher volatility than inverse volatility. These reference portfolios are not recommendations and are not constrained to the search's five-point grid. They illustrate the historical tradeoff, not expected future performance.

The default search selected the same 65% BIL / 35% VT allocation with a 10% or 30% floor, so the higher floor was not binding in that case. The prior data sample selected 70% BIL / 30% VT, with 6.07% estimated return and 4.54% volatility; the refresh also changed the sample period and provider-adjusted values, so the difference is not attributable to a single cause.

Across further in-sample tests, the 10% and 30% floors select the same mix at 6% and 8% objectives. At a hypothetical 9% objective and zero additional cost, the 10% floor permits a 20% BIL / 80% VT mix, while the 30% floor leaves no feasible mix on the model's five-point grid. With a 6% objective and 0.50% additional annual cost, both floors select 55% BIL / 45% VT, with an estimated 6.28% net return and 6.75% volatility. These alternative mandates are sensitivity tests, not proposed allocations or forecasts. See `reserve-sensitivity.md`.

Vanguard's September 30, 2026 fact sheet lists NVIDIA as **4.6% of VT**. Applying that dated weight to the current 35% VT sleeve implies roughly **1.61% indirect NVIDIA exposure**, before holdings change; the dates do not match. [Source: Vanguard VT fact sheet](https://workplace.vanguard.com/assets/corp/fund_communications/pdf_publish/us-products/fact-sheet/F3141.pdf) Under an illustrative static scenario with VT down 30% and BIL flat, the current portfolio would decline 10.50%. A separate stocks-and-bonds-down scenario gives −7.00%; IEF and LQD shocks have no effect at their current zero weights. These are assumed sleeve moves, not forecasts or evidence that the 30% floor hedges NVIDIA. See `portfolio-stress.md`.

Applying today's candidate weights retrospectively to the same sample gives a worst rolling 12-month return of **−5.37%** across 49 windows, assuming monthly rebalancing and no costs. Because the weights were selected using the full sample, this has look-ahead and is not an out-of-sample backtest or a forecast.

The 30% floor is a classroom design assumption, not a calibrated hedge. The refreshed raw provider responses are saved, but adjustments have not been reconciled transaction by transaction and are not strictly point-in-time. The corporate screen is a controlled annual-filing reconstruction, not a current assessment. A missing or unknown panel verdict now blocks the decision rather than silently passing the input.

## Monitoring and reversal

Keep the decision at **defer** if the source data cannot be reproduced, a panel input is missing, an approved mandate is infeasible, or the reserve rule lacks a defensible connection to the committee's risk budget. Reconsider after refreshing the filings and holdings, auditing the price source and partial-month treatment, defining the mandate and testing relevant portfolio-level stresses. Any change in company verdicts, material holdings exposure, objectives, costs or constraints triggers a rerun and documented committee review; it does not automatically authorize capital deployment.

**Proposed monitoring, subject to committee approval:** Review the paper system at each month-end and within five business days after a trigger is identified. Triggers include missing or stale evidence, a changed verdict or material exposure, a changed mandate or cost, no feasible mix, or a breach of the applicable BIL floor. Also refer the process for review if any sleeve changes by 20 percentage points or more across pre-specified comparable estimation windows. These timing and magnitude thresholds are proposed governance assumptions, not established risk limits or trading instructions. Maintain deferral until the committee approves a mandate and the source and rule validation supports a different decision.

AI-tool disclosures, challenged output, tests and the December 7 changed-input record are in `validation-and-ai-use.md`. The prediction was committed before the student-reported run; the student reports the record is accepted. The December 3 test is preserved separately.
