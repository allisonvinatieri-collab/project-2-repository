# Visible executed output — classroom prototype

**AI announcement:** Purdue GenAI Studio and OpenAI Codex assisted with explanations, code and documentation; the student owns the analysis and decision. **Education, not investment advice.**

Executed December 3, 2026 from the capstone folder using Python and `capstone_engine.integrated_decision` with the default inputs. This is an executed engine result, not a screenshot of a recorded app session. The app displays the same default calculation; reproduce it with the README instructions.

## Material inputs and dates

| Input | Value |
| --- | --- |
| Corporate input | NVDA, reconstructed v2, information cutoff 2026-11-30 |
| Screen verdicts | Buffett pass, Graham pass, Burry fail |
| Historical prices | `Lab_15_prices.csv`, labels 2021-11-01 to 2026-10-20; final observation is partial-month per the source record |
| Net historical-return objective | 6.00% annualized |
| Base / effective BIL floor | 10% / 30% |
| Additional annual cost assumption | 0.00% |

## Executed result

| Portfolio sleeve | Weight |
| --- | ---: |
| BIL | 70% |
| IEF | 0% |
| LQD | 0% |
| VT | 30% |

Estimated annualized historical net return: **6.07%**. Estimated annualized volatility: **4.54%**. BIL reserve weight: **70%**.

**Portfolio action:** Hold any allocation at pilot status and resolve the corporate fail before capital deployment. **System recommendation:** defer decision use.

The corporate input is a reconstructed controlled snapshot, not a current screen. The 30% floor is an unvalidated classroom assumption; it was nonbinding in the examined default case and is not established as a hedge. Historical estimates are not forecasts. See `docs/step-2-evidence-and-interface.md` and `docs/validation-and-ai-use.md` for sources, tests and outstanding limitations.

For additional executed comparisons at other objectives and an illustrative stress, see `docs/reserve-sensitivity.md` and `data/reserve_sensitivity_results.json`. These do not replace the default result or the student's locked record.
