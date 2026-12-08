# Video 3 speaking draft — investment committee presentation

**Maximum 8:00.** Open with the app already running and your face visible. This is a rehearsal script, not a transcript of a recording. Bracketed directions are not spoken. Use the final submitted app and speak only to claims you understand.

**Before recording:** Open the running app in your browser, this speaking draft, `docs/decision-memo.md`, and `docs/reserve-sensitivity.md`. Keep them in separate tabs. In VS Code, click the specified file, press **Ctrl + F**, and type the search term in each bracketed instruction. For the app, scroll to the named heading. Bracketed directions are for you and are not spoken. The app must be running at the start; you do not need to enter an API key for this video. Keep any key off screen. Rehearse with a timer, allowing time to change screens.

## Live opening and committee decision

[Start recording with your face and the running app visible. At the top of the app, show `Two-part committee recommendation`: `Review / hold` and `DEFER`.]

OpenAI Codex assisted with code, research, and documentation. Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and the decision. This project is for education, not investment advice.

My recommendation is to keep the portfolio candidate for paper review only and not deploy capital. My 2nd recommendation is to defer approving the system for decision use. I ask the committee to authorize further research, source verification, and mandate development—not capital deployment.

[Stay in the app. Scroll to `Cross-component integration` and show the NVIDIA verdicts and the base and effective BIL floors.]

The app combines a corporate screen with a portfolio search. The current NVIDIA panel reports Buffett pass, Graham pass, and Burry fail under the documented classroom rules. A fail raises the default minimum BIL reserve from 10% to 30%. This classroom decision rule gives the committee a direct way to see how a corporate finding affects the portfolio's investment constraints.

## Current result and evidence

[Stay in the app. Show `Investment mandate` in the left sidebar: the net historical-return objective is 0.06, the base BIL floor is 0.10, and the annual cost is 0. Scroll to `Integrated allocation result` and show the weights and return and volatility metrics.]

With the default 6% historical-return objective and no additional annual cost, the candidate is 65% BIL and 35% VT, with no IEF or LQD. Its historical net-return estimate is 6.10% and estimated annualized volatility is 5.28%. This is 1 candidate from a constrained search, not an approved allocation range. The estimates are historical and do not promise future returns.

[Open `docs/decision-memo.md`. Press Ctrl + F and search for `Evidence and integration`. Show the paragraph with the NVIDIA filing figures.]

The corporate snapshot is a reconstruction with an information cutoff of November 30, 2026. The Burry cash-flow rule requires operating cash flow to be at least net income in each tested year. In fiscal 2026, NVIDIA's reported operating cash flow was about $102.7 billion, below net income of about $120.1 billion. That fails this rule; it does not prove financial distress.

The price sample contains monthly adjusted-price observations through November 2026 and was retrieved in December. The labels identify months rather than independently verified trading dates, and later vendor adjustments may be present. These limits matter because the estimated return and volatility depend on the sample.

## Alternatives and what changes the result

[Return to the running app. Scroll to `Compare portfolio baselines` and show the equal-weight, inverse-volatility, and constrained-candidate rows.]

The equal-weight reference produces a 3.15% historical net-return estimate and 7.5% volatility. With 25% BIL, it misses both the 6% objective and the 30% effective floor. The inverse-volatility reference produces a 3.49% return and 1.3% volatility. It meets the reserve floor but misses the return objective. These are unconstrained reference portfolios, not recommendations. The constrained candidate meets both modeled conditions but has higher volatility than the inverse-volatility reference.

[Stay in the app. Scroll to `Compare the base and effective BIL floors`, expand it, and click `Run floor comparison`. Show the two rows. Then open `docs/reserve-sensitivity.md`, press Ctrl + F, and search for `9%` to show the separate hypothetical case in the table.]

The higher minimum does not change the default candidate: both the 10% and 30% floors select the same 65% BIL / 35% VT mix. At a hypothetical 9% objective, the lower floor permits a 20% BIL and 80% VT candidate, while the 30% floor leaves no feasible mix on the 5-point grid. These results give the committee a clear view of the tradeoff between the reserve constraint and feasibility under different objectives.

## Risks and conditions for reconsideration

[Open `docs/decision-memo.md`. Press Ctrl + F and search for `Vanguard` to show the dated holdings example.]

The corporate screen gives the committee a company-specific view alongside the diversified portfolio. A dated Vanguard fact sheet listed NVIDIA at 4.6% of VT. Applying that dated weight to the 35% VT sleeve gives an illustrative 1.61% indirect exposure. Because holdings and dates change, this is exposure context rather than a forecast of loss.

[Return to the app and scroll to `Illustrative portfolio stress`. Show the `Equity selloff` row and the in-sample rolling-window note below it.]

Under a hypothetical 30% decline in VT with BIL flat, the current candidate has an illustrative 10.5% decline. The app also shows other hypothetical shocks. These are assumed scenarios, not probability estimates or forecasts. A retrospective rolling-window illustration uses weights chosen on the full sample, so it has look-ahead and is not an out-of-sample backtest.

The decision rests on 2 important boundaries. First, the 30% reserve floor is a classroom assumption; the analysis shows its effects in the model but does not establish it as a calibrated hedge. Second, the portfolio estimates use historical prices and are not forecasts. A missing or unknown corporate verdict blocks the decision rather than passing incomplete evidence as normal.

[Open `docs/decision-memo.md`. Search for `Proposed monitoring` to show the review schedule and triggers.]

I propose reviewing the paper system at each month-end and within 5 business days after a trigger. Triggers include a changed verdict or material exposure, missing source evidence, an infeasible mandate, or a change of at least 20 percentage points in a sleeve across pre-specified comparable windows. These are proposed governance assumptions subject to committee approval, not established trading limits. A rerun alone would not authorize deployment.

## Committee ask

[Return to the running app and show `Two-part committee recommendation`. Keep your face visible for the final ask.]

The system gives the committee a reproducible portfolio candidate, clear comparisons, and a direct view of how the corporate screen changes the investment constraint. The baseline and sensitivity results support retaining the candidate for paper review while the committee establishes a risk budget and evaluates the reserve rule.

My ask is to authorize the mandate and portfolio-level risk work needed for a later decision. I recommend no capital deployment and a defer decision for the system until that work supports approval. Thank you.
