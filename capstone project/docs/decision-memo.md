# Decision Memo — Integrated Financial Analysis System

**AI announcement:** OpenAI Codex assisted with code, research and documentation; Purdue GenAI Studio generated explanations and an evidence challenge. I am responsible for reviewing the analysis and owning the decision. **Education, not investment advice.**

**To:** Investment committee  
**From:** Allison Vinatieri, lead analyst  
**Date:** December 4, 2026  
**Status:** Classroom decision-support prototype; decision use deferred.

## Decision and committee ask

**Portfolio action:** Retain the candidate allocation for paper review only; do not deploy capital until the corporate screen and portfolio mandate are independently reviewed. **System decision:** defer approval for decision use. I ask the committee to authorize continued research and validation, not capital deployment.

The default historical search produced **70% BIL and 30% VT**, with no IEF or LQD. It is a single candidate from a constrained historical search, not an approved allocation range or a forecast. Before a range can be recommended, the committee needs an explicit risk budget, relevant stress scenarios, refreshed data and a justified reserve rule.

## Evidence and integration

The reconstructed NVIDIA panel has an information cutoff of **November 30, 2026**: Buffett pass, Graham pass and Burry fail. The Burry cash-flow rule requires operating cash flow at least equal to net income in every tested year. In fiscal 2026, NVIDIA reported $102.718 billion of operating cash flow and $120.067 billion of net income, so that particular rule fails. This is a rule-based finding, not proof of distress. The Buffett pass was reconstructed using a date-bounded SEC tag audit; the earlier snapshot's watch result and original-run uncertainty remain documented. [Source: NVIDIA annual report](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000038/a2026-annualxreportxwebxfi.pdf); see `step-2-evidence-and-interface.md` for the calculations.

The corporate verdict enters the investment component through an experimental rule: any screen fail raises the default minimum BIL reserve from **10% to 30%**. With a 6% annualized historical-return objective and zero additional annual cost, the search returned the allocation above, an estimated **6.07% historical net return** and **4.54% annualized volatility**. The price file has date labels from November 1, 2021 through October 20, 2026, including a partial final month. These estimates are based on historical data and are not promised future returns; see `visible-output.md` and `price-data-card.md`.

## Sensitivity, risks and conditions

The default search selected the same 70% BIL / 30% VT allocation with a 10% or 30% floor, so the higher floor was not binding in that case. Removing the partial final price observation also left the allocation unchanged, while the estimated return changed to 6.14% and volatility to 4.58%. Neither check establishes future stability or proves the reserve rule protects the portfolio.

Across further in-sample tests, the 10% and 30% floors select the same mix at 6%, 8% and 9% historical-return objectives. At a hypothetical 10% objective and zero additional cost, the 10% floor permits a 20% BIL / 80% VT mix, while the 30% floor leaves no feasible mix on the model's five-point grid. With a 6% objective and 0.50% additional annual cost, both floors select 60% BIL / 40% VT, with an estimated 6.36% net return and 6.01% volatility. These alternative mandates are sensitivity tests, not proposed allocations or forecasts. The details and reproducible output are in `reserve-sensitivity.md`.

Vanguard's September 30, 2026 fact sheet lists NVIDIA as **4.6% of VT**. Applying that dated weight to the illustrative 30% VT sleeve implies roughly **1.38% indirect NVIDIA exposure**, before holdings change. A hypothetical 50% NVIDIA-only decline with all other holdings unchanged would imply about a 0.69% portfolio loss; this simplified scenario is not a forecast or a complete stress test. [Source: Vanguard VT fact sheet](https://workplace.vanguard.com/assets/corp/fund_communications/pdf_publish/us-products/fact-sheet/F3141.pdf)

The 30% floor is a classroom design assumption, not a calibrated hedge. The saved price file lacks its original raw download record, and its adjustments have not been reconciled transaction by transaction. The corporate screen is a controlled annual-filing reconstruction, not a current assessment. A missing or unknown panel verdict now blocks the decision rather than silently passing the input.

## Monitoring and reversal

Keep the decision at **defer** if the source data cannot be reproduced, a panel input is missing, an approved mandate is infeasible, or the reserve rule lacks a defensible connection to the committee's risk budget. Reconsider after refreshing the filings and holdings, auditing the price source and partial-month treatment, defining the mandate and testing relevant portfolio-level stresses. Any change in company verdicts, material holdings exposure, objectives, costs or constraints triggers a rerun and documented committee review; it does not automatically authorize capital deployment.

AI-tool disclosures, the challenged output, tests and the in-progress Locked Changed-Input Record are in `validation-and-ai-use.md`. The instructor's ruling on the AI component's load-bearing status and the pre-run commit evidence remain to be confirmed.
