# Illustrative portfolio stress

Run `python portfolio_stress.py` from the capstone folder, or view the table in the app. Scenarios are invented one-period sleeve returns applied to fixed weights, without rebalancing, fees, correlations, probability estimates or a specified time horizon. They are **not** historical episodes, forecasts, a value-at-risk estimate or validated hedges.

| Scenario | BIL shock | IEF shock | LQD shock | VT shock | Impact on default 65% BIL / 35% VT |
| --- | ---: | ---: | ---: | ---: | ---: |
| Equity selloff | 0% | +3% | −5% | −30% | **−10.50%** |
| Stocks and bonds decline together | 0% | −10% | −15% | −20% | **−7.00%** |
| Broad risk-off with reserve loss | −1% | −5% | −20% | −35% | **−12.90%** |

The portfolio owns no IEF or LQD in the default allocation, so their assumed moves do not affect these particular totals. Each impact is the sum of weight × assumed sleeve return; for example, 65% × 0% + 35% × −30% = −10.50%. The bond shocks still matter if a different mandate selects those sleeves. The reserve-loss assumption is deliberately hypothetical and not an estimate of the probability or magnitude of BIL losses.

## Historical rolling-window illustration

Run `python historical_stress.py`. Applying the current 65% BIL / 35% VT target weights to the refreshed sample, rebalanced monthly without costs, produces a worst rolling 12-month return of **−5.37%**, for period labels December 2021 through December 2022, across 49 windows. The month-end labels identify periods; the exact quote dates have not been independently verified. Crucially, the weights were **selected using the entire sample** and then applied retrospectively. This introduces look-ahead and is an in-sample illustration, not evidence that this allocation was known then, an out-of-sample strategy backtest, or a prediction of future loss.

The earlier NVIDIA-only −0.69% illustration used the prior 30% VT allocation and September 30 holdings and remains historical evidence only. Applying the same 4.6% dated holdings share to today's 35% VT candidate gives 1.61% estimated indirect exposure; holdings and dates differ, and no company-specific response is assumed here. See `reserve-sensitivity.md` for floor/mandate comparisons and their limits.
