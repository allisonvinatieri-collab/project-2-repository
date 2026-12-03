# Price Data Card — Project 2

| Field | Record |
| --- | --- |
| File | `Lab_15_prices.csv` |
| Assets | BIL, IEF, LQD, and VT |
| Reported source and retrieval method | Yahoo Finance chart endpoint; the prior project's downloader requests its monthly `adjclose` field for each ticker. A reference copy is `data/Lab_15_download_prices_reference.py`. The original raw response is unavailable, so this does not independently prove how the saved CSV was generated. |
| Values | Monthly adjusted-close prices used to calculate monthly percentage returns |
| Sample boundary | 1 November 2021 through 20 October 2026; 60 price observations and 59 monthly returns |
| Intended use | Classroom historical-return, volatility, and correlation estimates for the constrained-search prototype |
| Controls | `estimates_from_prices` requires `Date` first, oldest-to-newest order, unique dates, and no missing values; the default known-answer test locks the resulting base allocation and metrics |
| Original retrieval timestamp | The static CSV does not preserve the original request timestamp. Its data boundary is evidenced by the dates in the committed file; a future production run must save the retrieval timestamp and raw response. |
| Adjustment method | [Yahoo's adjusted-close documentation](https://help.yahoo.com/kb/SLN28256.html) says applicable splits and dividend distributions are reflected through adjustment multipliers. This describes the provider's method; individual values and distributions in the saved CSV have not been reconciled against original raw responses or fund records. |
| Decision limitation | The sample is adequate for the classroom prototype but not sufficient for capital deployment without source verification, an adjustment-method audit, additional history, and implementation-cost/liquidity review. |

The price sample is deliberately separated from the point-in-time CPI monitoring input. The CPI data card and publication-date control are documented in `Lab_17.md`; CPI is not used to estimate returns or choose portfolio weights.

## File checks and remaining limits

On December 3, 2026, a local pandas check found 60 rows, the expected four ticker columns, no duplicate date labels, no missing values and no nonpositive prices. Date labels are increasing from 2021-11-01 to 2026-10-20; the final interval between labels is 49 calendar days. Monthly labels do not by themselves establish the valuation date represented by each observation, so do not infer a precise holding-period return from that interval alone. The prior downloader says it retained the current-day point in the final month; its raw response and exact original retrieval time were not preserved. Removing the final row changes the calculated result as recorded in `step-2-evidence-and-interface.md`.

Allison stated that she verified the source and adjustment method. Her specific verification steps and findings have not been supplied for this record. The documented Yahoo method and file checks are useful evidence, but are not a transaction-level reconciliation of each adjustment or proof of the saved CSV's original source.
