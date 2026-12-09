# Hypothetical mandate and forward-looking challenge

This is a fictional committee case developed on December 9, 2026. It is not an actual client's information, a committee-approved investment policy, or a validated recommendation.

## Decision and assumptions

Assume a $10 million endowment has a ten-year planning horizon, an initial annual distribution of $400,000 (4% of starting assets), and a goal of growing its nominal capital by 2% per year over that period. As a simple annual planning approximation, the gross portfolio return required before investment expenses is 4% + 2% = 6%. This arithmetic ignores changing asset values, payout timing, inflation, taxes and compounding; it is a planning hurdle, not a demonstrated sustainable spending rule. The model compares 6% to returns after a hypothetical total 0.20% annual expense drag. The $400,000 is assumed fixed for this initial illustration; future spending is not modeled.

Assume the committee wants at least $1 million available in a short Treasury-bill sleeve: 10% of initial assets or 2.5 years of the initial distribution. This provides a transparent basis for the hypothetical 10% floor, but BIL is a tradable ETF, not insured cash; its market value, distributions and liquidity can change. Portfolio weights and spending needs change over time, and this static floor is not a cash-flow schedule. A hypothetical tolerance of no more than a 10% immediate decline in a specified equity stress is a proposed review screen, not a guaranteed loss limit. The existing corporate-triggered 30% floor remains an experimental rule without a demonstrated connection to NVIDIA risk or the required distributions.

The committee is asked to defer capital deployment and commission a cash-flow schedule, risk budget and independent review. The legacy 6% historical screen, original 10% base floor and 30% heightened floor remain in the app for comparison; their original historical rationale was not recorded. The hypothetical case is a new prospective rationale, not a reconstruction of earlier intent.

## Dated forward-looking inputs

[PGIM's Q4 2026 Capital Market Assumptions](https://www.pgim.com/content/dam/pgim/us/en/pgim-center/active/documents/campaigns/PGIM_2027%20Capital%20Market%20Assumptions.pdf), Exhibit 9, as of September 30, 2026, reports ten-year gross asset-class forecasts. Use the annual arithmetic column for the one-year expected-return constraint and the ten-year planning context: U.S. Treasuries 5.73% as an imperfect IEF proxy, U.S. investment-grade bonds 6.68% for LQD, and unhedged global equities 7.39% for VT. For BIL use PGIM's 3.03% geometric cash forecast as an approximation because it gives no arithmetic cash figure. This mix of conventions is approximate; the resulting weighted value is an estimate of an average annual return, not a ten-year compound return. The asset classes are not the funds and differ in duration, credit, index coverage, expenses and reinvestment. Forecasts are gross of fees and taxes. We subtract a hypothetical 0.20 percentage point **total** annual expense drag from each proxy; it includes assumed fund and implementation costs and is not an additional charge on top of separate fund-fee deductions. Actual fees, spreads and taxes are not verified.

The optimizer uses the original five-point weight grid and historical covariance from the 60-month refreshed sample, rather than PGIM's forward covariance. This hybrid is useful for sensitivity, not an independently validated optimizer. Asset-return proxies are static; the model does not simulate annual rebalancing, distributions, fees by fund, inflation or fund tracking error. `python forward_sensitivity.py` reproduces all results below.

## Results and uncertainty

| Case | Result |
| --- | --- |
| Historical 65% BIL / 35% VT candidate evaluated with the forward proxies | 4.36% estimated average annual return after the assumed cost, below 6%. |
| 6% target, 30% BIL minimum, forward arithmetic proxies | No feasible mix on the five-point grid. Even the highest-return sleeve proxy with 70% allocated to it and 30% cash reaches only 5.88% after costs. |
| 6% target, 10% BIL minimum, same proxies | 10% BIL / 15% IEF / 70% LQD / 5% VT; 6.01% estimated average annual return and 8.59% historical-covariance volatility. Its high credit concentration and tiny margin warrant review; it is not a recommendation. |
| 30% floor and every arithmetic proxy reduced by 0.50 percentage point | No feasible mix. This is a hypothetical parallel shock, not a confidence interval or measured forecast error. |
| 30% floor and lower marginal return scenarios | No feasible mix. Treasury, investment-grade and global equity proxies use PGIM's respective 25th-percentile ten-year geometric outcomes of 4.99%, 5.29% and −0.31%; cash stays at 3.03%, and the 0.20% drag is applied. This is a deliberately adverse composite of separate marginal outcomes, not a joint portfolio percentile or a calibrated forecast-error buffer. Geometric returns are not equivalent to arithmetic inputs or an exact rebalanced portfolio compound return. |

PGIM's Exhibit 10 uses simulated return paths; its 25th percentile is a model-dependent outcome, not a guarantee. For global equities, the difference between PGIM's central 6.25% geometric forecast and its −0.31% lower marginal scenario is **6.56 percentage points per year**; the gap illustrates that the original 0.50-point shock is small relative to this particular modeled range. It does not measure the error of the portfolio's historical mean. PGIM's own 60/40 portfolio range is for a different portfolio and cannot be transferred to this allocation.

At the historical candidate weights, a hypothetical 30% VT fall and flat BIL produces a 10.50% portfolio decline before costs, exceeding the proposed 10% stress-review threshold by 0.50 percentage point. The scenario is not a forecast and does not cover other losses. These findings strengthen the case for deferral, not automatic trading.
