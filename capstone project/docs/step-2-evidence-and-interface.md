# Corporate sources and integration interface

Source and interface analysis dated December 3, 2026. The documented source and reconstruction limits apply; this is not a verified investment recommendation.

## Corporate source boundary

`data/corporate_snapshot.json` records NVDA, as-of 2026-11-30, Buffett watch, Graham pass and Burry fail. `Lab_19_panel_workbook.md` records the same verdicts and coded rules but not the underlying inputs or original extraction time. The following checks use the latest annual filing available at the snapshot date; they independently support parts of the screen, but do not reproduce the full original five-year extraction or establish when its verdicts were calculated.

### Filing checks, fiscal year ended January 25, 2026

The [SEC-hosted 2026 annual report](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000038/a2026-annualxreportxwebxfi.pdf) reports amounts in USD millions. Its filing accession is `0001045810-26-000038`. The Lab 19 Burry rule requires operating cash flow to be at least net income in **every** one of five years. The following comparisons establish a failure of that specific condition without needing to assume anything about the other years:

| Fiscal year ended | Operating cash flow | Net income | Rule comparison |
| --- | ---: | ---: | --- |
| 2022-01-30 | 9,108 | 9,752 | below income |
| 2023-01-29 | 5,641 | 4,368 | above income |
| 2024-01-28 | 28,090 | 29,760 | below income |
| 2025-01-26 | 64,089 | 72,880 | below income |
| 2026-01-25 | 102,718 | 120,067 | below income |

The two earlier rows come from NVIDIA's [SEC-hosted 2024 annual report](https://www.sec.gov/Archives/edgar/data/1045810/000104581024000106/a2024annualreport.pdf). For the latest year, the shortfall is $17,349 million (102,718 − 120,067). This supports a **fail on the coded cash-flow condition**, not an independent finding of financial distress. The other Burry condition passes on the 2026 balance sheet: liabilities 49,510 divided by equity 157,293 is approximately 0.315, below 2.0. Current assets 125,605 divided by current liabilities 32,163 is approximately 3.91, exceeding the Graham rule's 2.0 threshold. The five net income figures are all positive and rise from 9,752 to 120,067, satisfying the other two Graham checks and supporting its pass under the documented rules. Buffett's full verdict and the original extraction remain open.

### Buffett cross-check and discrepancy

The reused code defines ROE as income divided by **year-end**, not average, equity and its owner-earnings proxy as operating cash flow less selected XBRL capital-spending tag. Using the annual statements' **broader combined purchases of property, equipment and intangibles** as a proxy (not yet verified as the exact XBRL tag used by the code) yields:

| Fiscal year | Income / year-end equity | ROE | Operating cash flow less combined purchases (USD millions) |
| --- | --- | ---: | ---: |
| 2022 | 9,752 / 26,612 | 36.6% | 8,132 |
| 2023 | 4,368 / 22,101 | 19.8% | 3,808 |
| 2024 | 29,760 / 42,978 | 69.2% | 27,021 |
| 2025 | 72,880 / 79,327 | 91.9% | 60,853 |
| 2026 | 120,067 / 157,293 | 76.3% | 96,676 |

Sources: the 2024 and 2026 reports above and NVIDIA's [2023 results balance sheet](https://investor.nvidia.com/news/press-release-details/2023/NVIDIA-Announces-Financial-Results-for-Fourth-Quarter-and-Fiscal-2023/default.aspx). These proxy figures pass all three documented Buffett rules, which **conflicts with the saved `watch` verdict**. Do not silently overwrite it: the original output, XBRL tag selection, point-in-time filing selection and exact original run are missing. A fresh, date-bounded rerun and tag-level reconciliation are needed before accepting either verdict. The code selects the latest filing for each period without an as-of filter, so a present-day rerun alone would not prove the 2026-11-30 state.

**Tag-selection finding:** The reused `tagged_values` returns the first preferred tag with *any* qualifying observations across its entire history, rather than filling missing fiscal years from the fallback tag. The capital-spending priority is `PaymentsToAcquirePropertyPlantAndEquipment`, then `PaymentsToAcquireProductiveAssets`. If the first tag has old observations but not the five relevant years, the second tag is never tried, potentially leaving owner earnings `not known` and producing `watch`. This is a code-path hypothesis, not proof of the original run: the SEC companyfacts endpoint could not be retrieved through the available web reader, so its historical tag coverage and selected accession for each year have not been verified. The actual [2026 Form 10-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm) is accession `0001045810-26-000021` (the annual-report PDF linked above is a separate filing). A date-bounded raw companyfacts extract and exact tag audit remain necessary. Do not replace the original `watch` based on this hypothesis.

**SEC audit result:** `data/sec_tag_audit.py` retrieved SEC companyfacts and saved the relevant annual facts, filing dates and accessions in `data/nvda_capex_tag_audit.json`, filtered to filings on or before 2026-11-30. The preferred `PaymentsToAcquirePropertyPlantAndEquipment` tag contains three eligible observations with period ends in 2010–2012; the fallback `PaymentsToAcquireProductiveAssets` has eligible observations for all five fiscal years 2022–2026. Running the original `tagged_values` function on the saved, date-filtered tag facts selected the old tag and returned `None` for all five recent fiscal ends. Missing owner earnings would then make the corresponding checks `not known` and the panel's overall verdict `watch`. This reproduces the mechanism, but does not prove the actual historical run used precisely this data or caused the saved verdict: its original output was not preserved.

The fallback values, using the latest qualifying filing by the cutoff for each fiscal year, are USD millions: 976 (2022; accession `0001045810-24-000029`), 1,833 (2023; `0001045810-25-000023`), and 1,069, 3,236 and 6,042 (2024–2026; `0001045810-26-000021`). Together with the filing values in the table above, these support a **pass under the stated Buffett checks with the fallback tag**. It is a corrected analytical reconstruction, not a recovered original run. `screen_reconciliation.py` applies tag preference per fiscal year to the saved audit and recomputes the three Buffett checks using the documented filing values. The historical `data/corporate_snapshot.json` remains unchanged; the active `data/corporate_snapshot_v2.json` records the reconstructed pass, retains Graham pass and Burry fail, and labels its cutoff and limitations. The original lab's parent-repository source is preserved; this capstone adds a separate reconciliation rather than silently rewriting the earlier project. The SEC identity is provided via an environment variable and is not saved in the audit file.

**Effect on the integrated decision:** The original and reconstructed snapshots differ only in Buffett's watch/pass for this purpose; Burry remains fail. An automated comparison of the full integrated outputs shows the same heightened classification, 30% effective floor, allocation, action and defer system recommendation for the default mandate. This is an AI-assisted validation comparison, not the student's AI-off Locked Changed-Input Record.

NVIDIA's [annual reports](https://investor.nvidia.com/financial-info/annual-reports-and-proxies/default.aspx) provide primary filings. Its [fiscal 2027 third-quarter release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/default.aspx) concerns the quarter ended October 25, 2026 and shows additional information existed before the snapshot date. Annual and quarterly figures have different periods; do not mix them into the annual rules without an explicit method. Next: preserve the actual filing facts, fiscal periods, filing dates and checks needed to reproduce each verdict, and compare them with the reported snapshot.

## Investment data boundary

The local `Lab_15_prices.csv` contains BIL, IEF, LQD and VT, 60 observations dated November 1, 2021 through October 20, 2026. `docs/price-data-card.md` describes the reused Yahoo Finance monthly `adjclose` source, unknown original retrieval timestamp and unaudited adjustment method. The earlier universe note calls October 20, 2026 the download date, but the raw retrieval record is unavailable; treat that date as a reported date, not independently confirmed. The last observation is a partial-month current-day point per the original downloader, so equal-month frequency and annualization deserve particular scrutiny.

`estimates_from_prices` computes mean monthly percentage change times 12 and monthly standard deviation times square root of 12; the optimizer searches nonnegative weights on a 5-percentage-point grid. The 6% objective is a historical estimate hurdle, not a guaranteed return. Preserve a raw-source audit and verify each date, adjustment basis and the partial-month treatment before relying on results.

**Prior-sample partial-month sensitivity:** removing the 2026-10-20 observation leaves 59 price observations through 2026-09-01 and 58 returns, with the same 6% objective, 30% floor and zero annual cost. The selected mix remained 70% BIL / 30% VT; estimated net return changed from 6.0700% to 6.1420% and annualized volatility from 4.5418% to 4.5786%. `data/prices_complete_months.csv` preserves the comparison sample. This isolates the effect of that final record in that case; it does not validate Yahoo adjustments or identify the exact underlying valuation date for every monthly label. The app now uses the separately preserved refreshed complete-month-period sample described in `price-data-card.md`.

## Interface and preliminary decision

The two paragraphs immediately below document the **prior** 70% BIL / 30% VT sample and are retained as historical evidence, including the student's original changed-input session. They are not the refreshed default. The current default is 65% BIL / 35% VT; see `visible-output.md`, `reserve-sensitivity.md` and `portfolio-stress.md`.

The snapshot transmits categorical investor verdicts, not NVDA exposure, fund holdings, stress loss, or an empirically estimated relationship, to the allocation engine. A fail selects a minimum 30% BIL floor and a defer/hold action. It is a design assumption, not evidence that 30% is an appropriate hedge or protects the portfolio from NVDA-specific risk. [Vanguard's VT fact sheet](https://workplace.vanguard.com/assets/corp/fund_communications/pdf_publish/us-products/fact-sheet/F3141.pdf), as of September 30, 2026, lists NVIDIA at 4.6% of fund net assets. Illustratively applying that dated weight to a 30% VT allocation gives approximately 1.38% indirect NVIDIA exposure (30% × 4.6%); holdings and weights change, and the two dates are not matched. This is a rough exposure calculation, not a loss forecast or justification for the reserve rule. The candidate allocation contained 70% BIL in both the 10% and 30% floor comparisons already recorded, so this constraint was not binding in that particular case. The 30% floor remains an experimental scenario, not a validated policy. The app now defers decision use even if all screens pass; an all-pass screen cannot by itself validate the system. A supported mandate and independent stress analysis are needed before any change to that posture.

**Illustrative single-name shock, not a backtest:** Assume VT's NVIDIA weight stays at the September 30 value of 4.6%, VT is 30% of the portfolio, NVIDIA falls 50%, every other holding and BIL remain unchanged, and there are no fees or rebalancing. The direct arithmetic impact is 0.30 × 0.046 × −0.50 = **−0.69% of portfolio value**. This does not model correlated declines, changing holdings, fund tracking, timing, or the probability of the shock. Both the 10% and 30% floor searches produced the same 70/30 allocation in the recorded case, so the shock result is identical for both; the higher floor provides no incremental protection **in this scenario**. It does not prove the floor can never matter. No evidence here calibrates 30% to a risk budget; retain it only as a clearly labeled classroom sensitivity and defer decision use, rather than claim it is a validated hedge. This post-hoc analysis is not the AI-off locked record.

**Student decision:** Allison elected to keep the 30% heightened BIL floor as an experimental classroom assumption. The evidence reviewed does not establish an optimal reserve level or demonstrate that this floor protects against issuer-specific risk. Decision use remains deferred pending a mandate, calibrated scenarios and further validation.

**Student review:** Allison stated that she reviewed the reconstructed inputs, verified the price data's source and adjustment method, and reviewed the draft evidence graph and three-risk failure budget. The specific verification steps, sources consulted, timing and findings for the price adjustment method were not provided in the conversation; these should be recorded before treating that verification as reproducible evidence. The original retrieval timestamp remains unavailable in the existing data card.

## Shared-input failure test and repair

Expected contract: all three named investor verdicts must be present and explicitly `pass`, `watch`, or `fail` before a corporate status can reach the investment decision. Previously an empty verdict map could be classified as normal and allow an approval branch, despite missing evidence. The repaired `corporate_risk_status` rejects missing, extra or unrecognized verdicts; `capstone_app.py` displays decision unavailable and stops. `tests/test_capstone_engine.py::test_missing_or_unknown_corporate_verdict_blocks_decision` exercises a missing Burry verdict and an explicit `not known` verdict through the integrated decision. This protects the interface against those cases, but does not prove the recorded verdicts are accurate or establish portfolio protection.

This test is separate from the student's December 7 Locked Changed-Input Record, which is documented in `validation-and-ai-use.md`.

## Next evidence to assemble

- The student should independently review the reconstructed pass, source inputs, versioned snapshot and tests; the original run remains unavailable.
- A rationale or revised decision rule that matches the actual investment exposure and mandate; update holdings when relevant.
- Raw price retrieval evidence and investigation of the incomplete final month.
- An evidence graph, three-item failure budget, independent student review, and a finance-grounded cross-component scenario and decision disposition.
