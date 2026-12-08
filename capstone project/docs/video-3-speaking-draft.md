# Video 3 speaking draft — investment committee presentation

**Maximum 8:00.** Open with the app already running and your face visible. This is a rehearsal script, not a transcript of a recording. Bracketed directions are not spoken. Use the final submitted app and speak only to claims you understand.

**Before recording:** Open the running app in your browser, this speaking draft, `docs/decision-memo.md`, and `docs/reserve-sensitivity.md`. Keep them in separate tabs. In VS Code, click the specified file, press **Ctrl + F**, and type the search term in each bracketed instruction. For the app, scroll to the named heading. Bracketed directions are for you and are not spoken. The app must be running at the start; you do not need to enter an API key for this video. Keep any key off screen. Rehearse with a timer, allowing time to change screens.

## Live opening and committee decision

[Start recording with your face and the running app visible. At the top of the app, show `Two-part committee recommendation`: `Review / hold` and `DEFER`.]

OpenAI Codex assisted with code, research, and documentation. Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and the decision. This project is for education, not investment advice.

My recommendation is to keep the portfolio candidate for paper review only and not deploy capital. My second recommendation is to defer approving the system for decision use. I ask the committee to authorize further research, source verification, and mandate development—not capital deployment.

[Stay in the app. Scroll to `Cross-component integration` and show the NVIDIA verdicts and the base and effective BIL floors.]

The app combines a corporate screen with a portfolio search. The current NVIDIA panel reports Buffett pass, Graham pass, and Burry fail under the documented classroom rules. A fail raises the default minimum BIL reserve from ten percent to thirty percent. This is a classroom decision rule that connects the corporate screen to the portfolio. My analysis shows how it affects the model, but it does not establish the thirty-percent floor as a calibrated hedge.

## Current result and evidence

[Stay in the app. Show `Investment mandate` in the left sidebar: the net historical-return objective is 0.06, the base BIL floor is 0.10, and the annual cost is 0. Scroll to `Integrated allocation result` and show the weights and return and volatility metrics.]

With the default six-percent historical-return objective and no additional annual cost, the candidate is sixty-five percent BIL and thirty-five percent VT, with no IEF or LQD. Its historical net-return estimate is six-point-one-zero percent and estimated annualized volatility is five-point-two-eight percent. This is one candidate from a constrained search, not an approved allocation range. The estimates are historical and do not promise future returns.

[Open `docs/decision-memo.md`. Press Ctrl + F and search for `Evidence and integration`. Show the paragraph with the NVIDIA filing figures.]

The corporate snapshot is a reconstruction with an information cutoff of November thirtieth, twenty twenty-six. The Burry cash-flow rule requires operating cash flow to be at least net income in each tested year. In fiscal twenty twenty-six, NVIDIA's reported operating cash flow was about one hundred two-point-seven billion dollars, below net income of about one hundred twenty-point-one billion dollars. That fails this rule; it does not prove financial distress.

The price sample contains monthly adjusted-price observations through November twenty twenty-six and was retrieved in December. The labels identify months rather than independently verified trading dates, and later vendor adjustments may be present. These limits matter because the estimated return and volatility depend on the sample.

## Alternatives and what changes the result

[Return to the running app. Scroll to `Compare portfolio baselines` and show the equal-weight, inverse-volatility, and constrained-candidate rows.]

The equal-weight reference produces a three-point-one-five percent historical net-return estimate and seven-point-five percent volatility. With twenty-five percent BIL, it misses both the six-percent objective and the thirty-percent effective floor. The inverse-volatility reference produces a three-point-four-nine percent return and one-point-three percent volatility. It meets the reserve floor but misses the return objective. These are unconstrained reference portfolios, not recommendations. The constrained candidate meets both modeled conditions but has higher volatility than the inverse-volatility reference.

[Stay in the app. Scroll to `Compare the base and effective BIL floors`, expand it, and click `Run floor comparison`. Show the two rows. Then open `docs/reserve-sensitivity.md`, press Ctrl + F, and search for `9%` to show the separate hypothetical case in the table.]

The higher minimum does not change the default candidate: both the ten-percent and thirty-percent floors select the same sixty-five–thirty-five mix. At a hypothetical nine-percent objective, the lower floor permits a twenty-percent BIL and eighty-percent VT candidate, while the thirty-percent floor leaves no feasible mix on the five-point grid. These outcomes illustrate a possible tradeoff between a reserve constraint and feasibility; neither proves the reserve is an effective hedge.

## Risks and conditions for reconsideration

[Open `docs/decision-memo.md`. Press Ctrl + F and search for `Vanguard` to show the dated holdings example.]

The main risk is that the system connects one company's screen to a broad portfolio without a calibrated risk budget. A dated Vanguard fact sheet listed NVIDIA at four-point-six percent of VT. Applying that dated weight to the thirty-five-percent VT sleeve gives an illustrative one-point-six-one percent indirect exposure, but holdings and dates change. That calculation is context, not a loss forecast or proof of protection.

[Return to the app and scroll to `Illustrative portfolio stress`. Show the `Equity selloff` row and the in-sample rolling-window note below it.]

Under a hypothetical thirty-percent decline in VT with BIL flat, the current candidate has an illustrative ten-point-five-percent decline. The app also shows other hypothetical shocks. These are assumed scenarios, not probability estimates or forecasts. A retrospective rolling-window illustration uses weights chosen on the full sample, so it has look-ahead and is not an out-of-sample backtest.

Before reconsidering system approval, I would refresh and verify the company filings and holdings, audit the price source and adjustments, agree on the committee's objective and risk budget, and test a defensible portfolio-level rationale for the reserve rule. A missing or unknown corporate verdict blocks the decision rather than passing incomplete evidence as normal.

[Open `docs/decision-memo.md`. Search for `Proposed monitoring` to show the review schedule and triggers.]

I propose reviewing the paper system at each month-end and within five business days after a trigger. Triggers include a changed verdict or material exposure, missing source evidence, an infeasible mandate, or a change of at least twenty percentage points in a sleeve across pre-specified comparable windows. These are proposed governance assumptions subject to committee approval, not established trading limits. A rerun alone would not authorize deployment.

## Committee ask

[Return to the running app and show `Two-part committee recommendation`. Keep your face visible for the final ask.]

The system gives the committee a reproducible portfolio candidate, clear comparisons, and a direct view of how the corporate screen changes the investment constraint. The results support retaining the candidate for paper review while the committee establishes a risk budget and evaluates the reserve rule.

My ask is to authorize the source verification, mandate development, and portfolio-level risk testing needed for a later decision. Until that work supports approval, I recommend no capital deployment and a defer decision for the system. Thank you.
