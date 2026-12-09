# Visible executed output — classroom prototype

**AI announcement:** Purdue GenAI Studio and OpenAI Codex assisted with explanations, code and documentation; I own the analysis and decision. **Education, not investment advice.**

Executed December 4, 2026 from the capstone folder using Python and `capstone_engine.integrated_decision` with the default inputs. This is an executed engine result, not a screenshot. The current app displays the same calculation; follow the README to reproduce it.

| Material input | Value |
| --- | --- |
| Corporate input | NVIDIA, reconstructed v2, information cutoff November 30, 2026; Buffett pass, Graham pass, Burry fail |
| Historical prices | Yahoo adjusted-close sample November 2021–November 2026; retrieved December 4, 2026; see `price-data-card.md` |
| Net historical-return objective | 6.00% annualized |
| Base / effective BIL floor | 10% / 30% |
| Additional annual cost assumption | 0.00%; fund-level expenses are reflected in fund prices |

| Portfolio sleeve | Weight |
| --- | ---: |
| BIL | 65% |
| IEF | 0% |
| LQD | 0% |
| VT | 35% |

Estimated annualized historical net return: **6.10%**. Estimated annualized volatility: **5.28%**. BIL reserve weight: **65%**.

**Portfolio action:** Hold any allocation at pilot status and resolve the corporate fail before capital deployment. **System recommendation:** defer decision use. The refreshed data changes the prior sample's 70% BIL / 30% VT, 6.07% return and 4.54% volatility; that earlier result is retained in the validation history and is not the current default.

**Reference comparison, executed December 7 with the same saved sample and zero additional cost:** Equal weight: 25% BIL / 25% IEF / 25% LQD / 25% VT; 3.15% historical net return, 7.50% volatility; fails the 6% objective and 30% floor. Inverse volatility: 87.87% BIL / 5.25% IEF / 4.14% LQD / 2.74% VT (rounded individually); 3.49% historical net return, 1.30% volatility; meets the 30% floor but fails the 6% objective. These are unconstrained references, not recommended allocations; rounding can affect the displayed weight total. The candidate uses the five-point grid, while reference weights do not.

**Hypothetical static shocks:** equity selloff −10.50%; stocks and bonds declining together −7.00%; broad risk-off including a reserve loss −12.90%. These are assumed sleeve shocks, not forecasts or historical backtests; see `portfolio-stress.md` for inputs and limitations.

**Historical illustration:** the worst rolling 12-month return was −5.37% across 49 windows, using current weights retrospectively, monthly rebalancing and no costs. Because those weights were selected on the full sample, this is in-sample and has look-ahead; it is not an out-of-sample backtest.

The corporate input is a reconstructed controlled snapshot, not a current screen. The 30% floor is an unvalidated classroom assumption, nonbinding in this default case and not established as a hedge. Historical estimates are not forecasts. See `step-2-evidence-and-interface.md`, `reserve-sensitivity.md` and `validation-and-ai-use.md` for source boundaries, tests and limitations.

**Forward-looking check, executed December 9:** With the fixed hypothetical ten-year mandate and dated PGIM asset-class proxies in `forward-mandate.md`, the historical candidate has a 4.36% estimated average annual return after a hypothetical 0.20% total annual cost; the 30% floor case is infeasible at 6%. With a 10% floor, the case selects 10% BIL / 15% IEF / 70% LQD / 5% VT, with 6.01% estimated return and 8.59% historical-covariance volatility. This is a separate approximate scenario; it is not the December 4 historical run or an approved allocation. Reproduce with `python forward_sensitivity.py`.
