# Reserve-rule sensitivity — historical classroom data

**Purpose:** Test whether the experimental 30% BIL floor changes feasibility or the selected allocation, and identify tradeoffs. These are AI-assisted exploratory tests performed December 4, 2026, not the student's AI-off Locked Changed-Input Record.

**Method:** Run `python reserve_sensitivity.py` from the capstone folder. The unrounded output is preserved in `data/reserve_sensitivity_results.json`, including the input-file SHA-256. The data consist of the saved BIL/IEF/LQD/VT adjusted-price sample with date labels November 2021–October 20, 2026; the final point is partial-month according to the source note. The optimizer searches long-only weights in five-percentage-point increments and selects the lowest estimated volatility among mixes meeting the indicated net historical-return hurdle and BIL floor. Returns are mean monthly changes times 12; volatility uses sample monthly standard deviation times the square root of 12. The annual cost, when specified, is subtracted from estimated gross return. These are in-sample estimates, not future forecasts or an out-of-sample backtest.

| Net historical-return objective | Additional annual cost | 10% BIL floor | 30% BIL floor |
| ---: | ---: | --- | --- |
| 6% | 0% | 70% BIL / 30% VT; 6.07% net return; 4.54% volatility | Same allocation and estimates |
| 8% | 0% | 45% BIL / 55% VT; 8.04% net return; 8.22% volatility | Same allocation and estimates |
| 9% | 0% | 30% BIL / 70% VT; 9.22% net return; 10.42% volatility | Same allocation and estimates; floor is exactly met |
| 10% | 0% | 20% BIL / 80% VT; 10.01% net return; 11.90% volatility | **No feasible mix** on the model's grid |
| 6% | 0.50% | 60% BIL / 40% VT; 6.36% net return; 6.01% volatility | Same allocation and estimates |

With the 6% objective, zero cost and a **75%** BIL minimum, the search also finds no feasible mix. This independently reproduces the type of infeasibility the student reported; it does not determine a continuous feasibility boundary or verify the original session's settings.

## Interpretation and illustrative stress

The 30% floor does not change the chosen allocation in the 6%, 8%, 9%, or cost case. At the 10% hurdle it prevents a candidate that the 10% floor permits: the lower-floor candidate holds only 20% BIL. The appropriate action in the model is no allocation, rather than claiming a return target is met. This is a comparison of hypothetical mandates on one historical sample, not an endorsement of the 10% objective or the 20/80 allocation. An infeasible search is not proof that no possible investment outside this four-fund, long-only, 5%-grid model can meet the target.

As a transparent stress calculation, suppose VT returns −30%, BIL returns 0%, and the portfolio is not rebalanced during the shock. The 70% BIL / 30% VT candidate would return approximately −9%; the 20% BIL / 80% VT candidate would return approximately −24%. These candidates come from **different return objectives**, so the calculation is not an apples-to-apples estimate of the floor's incremental effect at a common objective. The assumed shocks are illustrative; correlations, price paths, transaction costs, tracking error and other positions are omitted. Neither this calculation nor a single-issuer shock establishes that a 30% minimum is an effective NVIDIA hedge.

**Decision:** retain 30% as the student's experimental classroom rule while deferring decision use. A committee-approved risk budget, matched historical exposure and defensible forward-looking stress process would be needed to calibrate a minimum and judge its tradeoffs.
