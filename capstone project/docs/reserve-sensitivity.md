# Reserve-rule sensitivity — refreshed historical classroom data

**Purpose:** Test whether the experimental 30% BIL floor changes feasibility or the selected allocation. These are AI-assisted exploratory tests performed December 4, 2026, not the student's AI-off Locked Changed-Input Record.

**Method:** Run `python reserve_sensitivity.py` from the capstone folder. Unrounded output and the price-file SHA-256 are in `data/reserve_sensitivity_results.json`. The refreshed Yahoo adjusted-close sample covers 61 complete monthly periods from November 2021 through November 2026, retrieved December 4; month-end labels are period labels, not independently confirmed trading dates. The optimizer searches long-only BIL/IEF/LQD/VT weights in five-percentage-point steps and minimizes estimated volatility subject to the net historical-return objective and BIL floor. Returns are mean monthly changes times 12; volatility is sample monthly standard deviation times the square root of 12. The additional annual cost is subtracted from the historical estimate. The data are in-sample, not forecasts or a backtest.

| Net historical-return objective | Additional annual cost | 10% BIL floor | 30% BIL floor |
| ---: | ---: | --- | --- |
| 6% | 0% | 65% BIL / 35% VT; 6.10% net return; 5.28% volatility | Same allocation and estimates |
| 8% | 0% | 35% BIL / 65% VT; 8.13% net return; 9.69% volatility | Same allocation and estimates |
| 9% | 0% | 20% BIL / 80% VT; 9.15% net return; 11.90% volatility | **No feasible mix** on the model's grid |
| 10% | 0% | No feasible mix | No feasible mix |
| 6% | 0.50% | 55% BIL / 45% VT; 6.28% net return; 6.75% volatility | Same allocation and estimates |

At a 6% objective, zero additional cost and a 75% BIL minimum, the search also finds no feasible mix. The 30% floor does not change the selected allocation at the 6% and 8% objectives or in the cost case. At the 9% objective it excludes the lower-floor candidate, which holds only 20% BIL, and the grid search finds no alternative. Infeasibility applies only to this fixed sample, four-fund universe, assumptions and grid—not every possible investment or future return. These alternative objectives are hypothetical, not recommendations.

For a stress that includes equities and bonds falling together, see `portfolio-stress.md`. That test holds the selected weights fixed and specifies sleeve shocks; it does not calibrate the floor or establish protection. The old, incomplete-month sample and its earlier sensitivity output are preserved in `Lab_15_prices.csv` and `data/reserve_sensitivity_results_original.json` as historical evidence; they are not the current default. The student’s original changed-input test used the earlier app and remains preserved separately.

**Decision:** Retain 30% as an experimental classroom rule while deferring decision use. A committee-approved risk budget, exposure estimates and defensible forward-looking stresses would be needed to calibrate a minimum and judge its tradeoffs.
