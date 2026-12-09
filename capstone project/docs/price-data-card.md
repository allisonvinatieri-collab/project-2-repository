# Price Data Card — Capstone and Project 2 baseline

## Active refreshed sample — December 4, 2026

`data/price_refresh/monthly_adjusted_prices.csv` is the current app input. `refresh_prices.py` retrieved Yahoo Finance chart JSON for BIL, IEF, LQD and VT at **2026-12-04 19:44:20 UTC**; four raw responses, request URLs, exchange timezones, USD currency, and SHA-256 hashes are preserved in `data/price_refresh/metadata.json` and its referenced files. The output contains 61 consecutive common monthly observations from November 2021 through November 2026, yielding 60 monthly returns; the December UTC month containing retrieval was excluded. The dates written to the CSV are **calendar month-end labels**, not independently verified last traded quote dates. The script checks for duplicate months, missing or nonpositive values, matching lengths and expected currency.

The saved field is Yahoo's `indicators.adjclose.adjclose`; Yahoo [describes its split and dividend adjustment method](https://help.yahoo.com/kb/SLN28256.html). This preserves the raw retrieval but does not independently reconcile every corporate action or establish the precise trading date underlying each monthly quote. The data were retrieved after November 30, so later vendor adjustments may be present; do not claim a strictly point-in-time dataset as of that date. Additional trading costs are a separate model assumption, and fund expenses are reflected in fund prices. See `visible-output.md` and `reserve-sensitivity.md` for the updated results.

`tests/test_price_refresh.py` verifies the stored SHA-256 digests, 61 consecutive selected months, exclusion of the retrieval month, and the saved values against the preserved provider JSON to eight-decimal CSV precision. `.gitattributes` preserves those files' bytes across Git checkouts so line-ending conversion does not invalidate the hashes. This establishes reproducibility from the captured provider responses, not the independent correctness of Yahoo's underlying prices or adjustment methodology.

## Prior Project 2 sample — retained baseline

| Field | Record |
| --- | --- |
| File | `Lab_15_prices.csv` |
| Assets | BIL, IEF, LQD, and VT |
| Reported source and retrieval method | Yahoo Finance chart endpoint; the prior project's downloader requests its monthly `adjclose` field for each ticker. A reference copy is `data/Lab_15_download_prices_reference.py`. The original raw response is unavailable, so this does not independently prove how the saved CSV was generated. |
| Values | Monthly adjusted-close prices used to calculate monthly percentage returns |
| Sample boundary | 1 November 2021 through 20 October 2026; 60 price observations and 59 returns. The final observation is a partial October month, not month-end; its final return must not be treated as a complete monthly return. |
| Intended use | Classroom historical-return, volatility, and correlation estimates for the constrained-search prototype |
| Controls | `estimates_from_prices` requires `Date` first, oldest-to-newest order, unique dates, and no missing values; the default known-answer test locks the resulting base allocation and metrics |
| Original retrieval timestamp | The static CSV does not preserve the original request timestamp. Its data boundary is evidenced by the dates in the committed file; a future production run must save the retrieval timestamp and raw response. |
| Adjustment method | [Yahoo's adjusted-close documentation](https://help.yahoo.com/kb/SLN28256.html) says applicable splits and dividend distributions are reflected through adjustment multipliers. This describes the provider's method; individual values and distributions in the saved CSV have not been reconciled against original raw responses or fund records. |
| Decision limitation | The sample is adequate for the classroom prototype but not sufficient for capital deployment without source verification, an adjustment-method audit, additional history, and implementation-cost/liquidity review. |

The price sample is separate from the earlier Project 2 CPI monitoring input. CPI is not used to estimate returns or choose weights in this capstone; the separate `Lab_17.md` reference belongs to the earlier project and is not included in this capstone folder.

## File checks and remaining limits

On December 3, 2026, a local pandas check found 60 rows, the expected four ticker columns, no duplicate date labels, no missing values and no nonpositive prices. Date labels are increasing from 2021-11-01 to 2026-10-20; the final interval between labels is 49 calendar days. Monthly labels do not by themselves establish the valuation date represented by each observation, so do not infer a precise holding-period return from that interval alone. The prior downloader says it retained the current-day point in the final month; its raw response and exact original retrieval time were not preserved. Removing the final row changes the calculated result as recorded in `step-2-evidence-and-interface.md`.

I stated that I verified the source and adjustment method. My specific verification steps and findings were not preserved in this record. The documented Yahoo method and file checks are useful evidence, but are not a transaction-level reconciliation of each adjustment or proof of the saved CSV's original source.

## Rights and privacy

Yahoo Finance data is third-party information. Its terms and permission for redistribution of the preserved raw responses and derived dataset have not been independently verified; the classroom repository is not a license for commercial reuse. Review the provider terms before distribution or other use. The saved prices contain public market observations, not client account information. The AI prompts send the displayed financial and decision evidence to the provider; do not enter confidential client information or credentials into the evidence.
