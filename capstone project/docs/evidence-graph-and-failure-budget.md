# Evidence graph, interface and failure budget

Prepared December 3, 2026. Analyst ownership and the final decision require the student's review. This is working evidence for a classroom system, not investment advice.

The student subsequently stated that she reviewed this evidence graph and the three-risk failure budget. Her chosen disposition is to retain the 30% heightened floor as an experimental assumption, with decision use deferred; the review does not itself complete the proposed tests.

| Claim | Decision use / component | Source and as-of | Convention / output | Check or limitation | Owner / reversal trigger |
| --- | --- | --- | --- | --- | --- |
| The Burry cash-flow rule fails | Corporate screen triggers review | [NVIDIA annual reports](step-2-evidence-and-interface.md), fiscal 2022–2026 | Annual operating cash flow versus net income, USD millions | Four annual comparisons are below income; this is a rule failure, not a distress diagnosis | Student; revisit if source facts or rule change |
| Graham rules pass | Corporate screen | Same annual filing evidence | Latest current ratio about 3.91; five annual earnings positive and grow first-to-last | Ratios recomputed from reported values; original run still not independently captured | Student; revisit if facts/threshold change |
| Buffett reconstruction passes | Corporate input | Active v2 reconstruction, cutoff 2026-11-30; `data/nvda_capex_tag_audit.json` | Five-year screen; original snapshot remains `watch` | Date-bounded SEC audit and per-year fallback reconstruction pass; original run not preserved | Student reports reviewing inputs; revisit if source or rule changes |
| Fail sets a higher BIL floor | Corporate-to-portfolio interface | `capstone_engine.py`, current snapshot | 10% base to 30% minimum when fail, with default inputs | Rule verified in test; post-hoc sensitivity shows no default change but infeasibility at a hypothetical 10% objective; not an established hedge | Student; revise if mandate or validation does not support it |
| Candidate allocation is 70% BIL / 30% VT | Classroom portfolio search | `Lab_15_prices.csv`, 2021-11-01 to 2026-10-20 | 6% historical-return hurdle, 5% allocation grid, zero cost | Both 10% and 30% floors yield same result; sample includes partial final month; source and adjustments require audit | Student; rerun if sample, mandate, cost or constraints change |
| NVIDIA is indirectly held through VT | Exposure context | [Vanguard VT fact sheet, September 30, 2026](https://workplace.vanguard.com/assets/corp/fund_communications/pdf_publish/us-products/fact-sheet/F3141.pdf) | 4.6% of VT; illustrative 30% VT × 4.6% = 1.38% portfolio | Dates and holdings can change; not a loss forecast or proof of floor efficacy | Student; update for current dated holdings |
| Defer decision use | Committee action/system | Current source and interface review | Paper-review candidate; no capital deployment | Snapshot discrepancy, historical data limits and uncalibrated floor remain | Student; reconsider only after evidence, mandate and tests support it |

## Interface audit

| Interface | Expected | Actual / test | Failure consequence | Response |
| --- | --- | --- | --- | --- |
| Panel verdicts to portfolio constraint | All three named, recognized verdicts | Missing/unknown test now raises an error | Missing facts could otherwise be misclassified as normal | Stop decision; resolve input before use |
| Issuer screen to diversified portfolio | Dated entity, exposure, mandate and justified transmission | Snapshot supplies a categorical verdict but no holdings weight or calibrated risk link | A single-issuer failure could imply an arbitrary portfolio rule | Treat 30% as experimental; defer use and test a supported alternative |
| Monthly prices to estimates | Consistent dates, price basis and full comparable periods | Last row is partial-month; sample source and adjustments not independently audited | Return and volatility estimates may be distorted | Compare excluding final row; retain limitation and audit raw source |
| AI response to reviewer | Anchored quotes and defensible interpretation | Guard checked quotes but accepted an unsupported stable-return claim | Incorrect statement could influence committee judgment | Human rejected claim; independently check meaning, not just format |

## Three-priority failure budget

| Priority | Failure mode | Evidence / uncertainty | Decision impact | Decisive test | Response / owner |
| ---: | --- | --- | --- | --- | --- |
| 1 | Unsupported issuer-to-reserve link | Dated indirect exposure is small and 30% floor is uncalibrated | Unjustified mandate or false hedge claim | Define risk budget and compare realistic portfolio-level scenarios and constraints | Defer use; student reviews proposed rule |
| 2 | Corporate verdict or date is wrong | Saved Buffett watch conflicts with active fallback-tag reconstruction; historical run not preserved | Wrong risk gate or misplaced confidence | Review date-bounded XBRL tags, calculations and snapshot provenance | Preserve both versions; student reports reviewing inputs; recheck if source changes |
| 3 | Historical price estimates misrepresent risk | Partial final month, unknown retrieval time and adjustment audit | Unrealistic return/volatility and candidate allocation | Audit raw adjusted data, date/frequency and sensitivity over suitable samples | Qualify or replace data; student verifies before use |

The exploratory tests here are not the required AI-off Locked Changed-Input Record.
