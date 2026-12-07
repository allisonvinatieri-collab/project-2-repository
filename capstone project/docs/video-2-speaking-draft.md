# Video 2 speaking draft — code, data flow, and validation

**Maximum 10:00.** Rehearse with the application and files open; the bracketed directions are not spoken. This is a speaking draft, not an actual transcript. Commands can be started before recording, but show the command and result rather than claiming a run that is not visible.

## Opening and reproduction

[Show your face and the repository README.]

OpenAI Codex assisted with code, research, and documentation. Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and the decision. This project is for education, not investment advice.

I will explain the data flow, the financial logic, the AI guard, and the tests that support the app. The README contains the setup instructions and repository map. A new user creates a Python environment, installs the requirements, runs the unit tests, and starts Streamlit. The financial calculations do not require an API key. For the AI features, a user can enter their own Purdue GenAI Studio key in the masked sidebar field on a trusted server. I will not display a key.

[Show the README commands and run `python -m unittest discover -s tests -v`, or show the visible result from an actual run.]

The current suite has twenty-five tests. A classmate also ran the current app, saw the baseline table and floor comparison, and tested the AI features with their own key. This is a usability and reproduction check; it does not validate the economic assumptions.

## Architecture and corporate input

[Show `capstone_app.py`, `capstone_engine.py`, and `data/corporate_snapshot_v2.json`.]

The Streamlit entry point is `capstone_app.py`. It gathers the mandate controls, calls the integration engine, and displays the recommendation, allocation, scenarios, and AI review. `capstone_engine.py` controls the corporate-risk classification, the BIL minimum, and the portfolio search.

The active input is the reconstructed NVIDIA snapshot with a November thirtieth information cutoff. Its Buffett and Graham rules pass and its Burry rule fails. The annual-filing reconstruction and source limits are documented in `docs/step-2-evidence-and-interface.md`. The original snapshot is retained separately; it had Buffett on watch. A date-bounded tag audit helped reconstruct the newer verdict, but it did not reproduce an unpreserved original run.

The engine requires the three named verdicts to contain recognized values. If a verdict is missing or unknown, it raises an error rather than treating incomplete information as normal. The test named `test_missing_or_unknown_corporate_verdict_blocks_decision` exercises that shared-input failure. A false normal classification could otherwise affect the reserve requirement and committee interpretation.

## Integration and portfolio calculation

[Show `reserve_floor_from_corporate_risk` and the portfolio search.]

The default base BIL minimum is ten percent. If the corporate panel contains a fail, the function uses the greater of the base floor and thirty percent. It passes that minimum, the return objective, and the additional-cost assumption to the investment search. The portfolio code estimates each sleeve's historical return and volatility and its correlations from the saved monthly adjusted prices. It then searches long-only weights in five-percentage-point steps and selects the lowest-volatility feasible mix on that grid.

The default uses a six-percent annualized historical net-return objective and zero additional annual cost. The result is sixty-five percent BIL, thirty-five percent VT, a six-point-one-zero percent historical net-return estimate, and five-point-two-eight percent volatility. Those are historical estimates, not forecasts. The snapshot is reconstructed, the price labels identify monthly periods, and vendor adjustments may not be strictly point-in-time.

[Show the app's baseline table.]

For context, equal weight and inverse volatility use the same sample and cost assumption. Equal weight has a three-point-one-five percent historical net return and fails both the default objective and BIL minimum. Inverse volatility has a three-point-four-nine percent return and meets the BIL minimum but misses the return objective. They are unconstrained references and are not rounded to the candidate's five-point grid. These comparisons explain the modeled tradeoff, not which portfolio will perform best in the future.

## Highest-risk validation and changed input

[Open the floor comparison in the app and select Run floor comparison.]

The most consequential design risk is the link between an individual company screen and a diversified portfolio's BIL minimum. The app shows the same sixty-five–thirty-five allocation with either the ten-percent base floor or the thirty-percent effective floor at the default objective. This comparison holds the sample, objective, cost, and grid fixed. The higher floor changes the constraint but does not change this selected allocation.

[Show `docs/reserve-sensitivity.md` or run `python reserve_sensitivity.py`.]

At a hypothetical nine-percent objective, the ten-percent floor permits a twenty-percent BIL and eighty-percent VT candidate, whereas the thirty-percent floor leaves no feasible grid mix. This is evidence that the constraint can change feasibility under another input. It is not a calibrated risk limit or proof that thirty percent hedges NVIDIA.

[Show `data/locked-changed-input-record.md` and its commit ID.]

Separately, my December seventh locked record changed the base floor from ten percent to twenty percent. My prediction expected the return to fall and the committee action to stay the same. The record says the effective floor stayed at thirty percent and the reported return and action stayed unchanged. Thus the action matched my prediction, but the expected return decrease did not occur. The prediction commit was made before the reported run. This record reports the original snapshot and earlier price sample, so its seventy-percent BIL result should not be presented as today's refreshed default. The older December third record is archived.

## AI workflow and limits

[Show `ai_evidence_review.py` and `review_workflow.py`.]

The challenge function sends the displayed evidence and asks the model to identify a possible cross-component concern. The guard checks the response structure and exact evidence quotations. The review workflow requires a human disposition and written check before a review record can be downloaded, and a fingerprint ties that review to the current inputs. The guard does not establish that the model's reasoning is true. The system remains deferred even if a review is completed. When the API is unavailable, the documented manual route uses the same prompt and guard.

[Show `docs/portfolio-stress.md`.]

The app also includes hypothetical sleeve shocks and an in-sample rolling-window illustration. The shocks are assumed, not forecasts. The rolling result uses weights selected on the full sample and therefore has look-ahead; it is not an out-of-sample backtest.

The system can reproduce the stated calculations and prevent some incomplete inputs, but it cannot establish that the experimental reserve rule is an appropriate hedge. That limitation is central to my decision to defer system use.
