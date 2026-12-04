# Validation and AI Use Record — Integrated Financial Analysis System

**AI announcement:** OpenAI Codex assisted with code, research and documentation; Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and decision. **Education, not investment advice.**

## Reuse disclosure

- Corporate component reused: `Lab_19_panel_workbook.md` and its SEC EDGAR panel evidence.
- Investment component reused: `Lab_15_portfolio.py`, `Lab_15_prices.csv`, and the Project 2 constrained-search logic.
- Integration: a corporate panel `fail` increases the BIL reserve constraint used by the investment search.
- The active price sample was refreshed on December 4, 2026; see `docs/price-data-card.md` and `data/price_refresh/metadata.json`. Earlier records below preserve the actual previous sample, prompts and results and must not be rewritten as if they used the new data.

## Required AI component

`ai_explanation.py::generate_explanation` sends the decision facts and a prompt to Purdue GenAI Studio to draft a natural-language committee explanation. `build_prompt` exposes the request; `validate_explanation` rejects digit characters, selected number words, links, markup, empty or overly long outputs. This guard does not establish semantic accuracy, detect every number expressed in words, or ensure the model preserves the decision; a human must check all claims and omissions. The deterministic engine remains authoritative. A student-reported live response, its displayed model ID, and its prompt are preserved below. Evaluate whether an optional explanation is sufficiently load-bearing under the course brief.

## Challenged AI output

### Cross-component challenge feature — live response and check

`ai_evidence_review.py::generate_review` requests a possible contradiction or missing assumption across corporate and portfolio evidence. The app displays the exact prompt before sending it. The output must be a four-field JSON object and include exact quotations from both evidence fields; `validate_review` rejects malformed responses and mismatched or short quotations. `review_workflow.py` requires a guard-passing challenge, human accept/qualify/reject disposition and written check rationale before exporting a review-evidence record. A fingerprint ties the record to current evidence and changing the inputs invalidates the session's review. The underlying calculation remains visible and the system remains deferred. The manual fallback uses the same guard. These checks do not prove a concern is true, establish causation, or detect every unsupported claim. The student supplied a current-input live review below; whether this feature satisfies the course's load-bearing requirement remains to be assessed with the instructor.

**Current-input Codex challenge:** The exact prompt and Codex-authored JSON are preserved in `data/codex_current_prompt.txt` and `data/codex_current_challenge.json`, with the quote/format guard result and Codex's source comparison in `docs/current-ai-challenge.md`. This separate challenge was not a live Purdue API response. The subsequent live Purdue review is recorded below; do not treat a passing quotation guard as validation of a claim.

### Current-input live Purdue review — December 4, 2026

The downloaded app record is preserved in `data/ai-review-evidence-2026-12-04.json`, including the exact prompt, raw response, model `gpt-oss:120b`, `api` route, UTC timestamp `2026-12-04T20:35:14.558470+00:00`, evidence and disposition. Codex verified that the record's evidence fingerprint, input values and prompt match the current default and that its raw response passes the format and exact-quotation guard. These checks do not establish the model's semantic accuracy.

**AI concern:** The model described the 65% reserve weight and an unvalidated experimental rule as an unsupported assumption, and characterized the rule as a source of heightened risk. It suggested comparing performance with and without the weight against a defined reserve methodology. The exact response is in the JSON file.

**Student disposition: qualify.** Allison wrote: “I agree that the rule needs validation but the AI should distinguish the 30% from the 65% selected weight and should not say the rule itself caused the corporate-risk classification.” The app uses 30% as the minimum floor, selected 65% BIL in this default run, and classifies corporate risk as heightened because a screen verdict is `fail`. At the 6% objective, the documented 10% and 30% floor searches select the same allocation; that does not prove a hedge. See `docs/reserve-sensitivity.md` and `docs/portfolio-stress.md`.

**Assistance disclosure:** Before Allison submitted her rationale, she asked Codex to explain “qualify”; Codex explained the floor/weight and classification distinctions and suggested where to check them. Her disposition and wording above are her reported review, but the conversation does not establish an additional unaided independent calculation. The app's success message records the review, not approval of the system or validation of the reserve.

### API failure and fallback checks

Automated tests use simulated responses to check missing-key handling without an outbound request, timeouts, an HTTP 401 without exposing the key or response body, null responses, malformed JSON and mismatched evidence quotes. These are simulations, not evidence of a live provider outage. The student previously reported the app's missing-key message, then successfully configured a live call. When the API fails, the README describes the brief's manual fallback: preserve the exact prompt, tool/model, pasted response, checks and student disposition. A manual fallback has not been performed or validated in this project. No fallback is automatically substituted into the app.

On December 3, 2026, Codex ran the 16-test local unit suite successfully and used Streamlit's `AppTest` to load the app: no app exceptions were reported and both AI buttons appeared. This is not a clean-environment or classmate cold run, nor an independent student verification of the code.

Before the December 4 price refresh, Codex reran the then-current 16 unit tests successfully and loaded the app with Streamlit AppTest. It reported no app exceptions and displayed DEFER, 6.07% historical net return, 4.54% annualized volatility and 70% BIL, consistent with the output record at that time. These are historical test results for the prior sample, not the current default, a new live API call or a separate classmate review.

### Classmate README cold run

The student reports that on December 3, 2026, a classmate followed the README, installed dependencies in a clean environment, ran the tests, started the app, reached it and found the output. The classmate used Windows, VS Code and Python 3.14.7, and tested the AI feature with their own API key. The student reports that the local run took about two minutes to load and the PowerShell run took about 15 seconds. The precise timing boundaries were not supplied. The classmate used the README's local and PowerShell commands and needed no fixes; specific errors or confusing instructions were not discussed. This is the student's account of the review; no separate reviewer log was supplied. A separate executed engine result was later captured in `docs/visible-output.md`; this classmate review did not independently verify that later artifact.

The classmate reviewed the version **before** the later refreshed prices, stress features and human-review workflow. A fresh cold run of the current version by a reviewer has not been reported.

**Student ownership confirmation:** Allison confirmed that she can explain the calculations, experimental reserve rule, AI guard's limitations and reason the system recommends deferral. This is her self-report; it does not constitute a separate recorded demonstration.

**Live record:** Student supplied the following prompt and response on December 3, 2026; exact call time was not supplied. Displayed model: `gpt-oss:120b`. The app reported that format and source-quote checks passed, and warned the concern was unverified.

```text
Review the corporate, portfolio and decision evidence for one potential cross-component contradiction or unsupported assumption. Do not claim that uncertainty is proven. Do not invent sources or recommend trades. Return ONLY a JSON object with exactly these keys: concern, corporate_quote, portfolio_quote, verification. The two quote fields must each be a short, exact substring copied from their named evidence field. The verification must describe a practical independent check.
Evidence:
{
  "corporate": "Company: NVIDIA Corporation; as of: 2026-11-30; verdicts: {\"Buffett\": \"watch\", \"Burry\": \"fail\", \"Graham\": \"pass\"}; risk: heightened; limitation: This is a controlled snapshot for offline capstone integration. Refresh and document the source before a decision-use recommendation.",
  "portfolio": "Base BIL floor: 0.1; effective BIL floor: 0.3; result: {\"gross_return\": 0.060699596709372854, \"net_return\": 0.060699596709372854, \"reserve_weight\": 0.7, \"return\": 0.060699596709372854, \"volatility\": 0.045418135325902644, \"weights\": {\"BIL\": 0.7, \"IEF\": 0.0, \"LQD\": 0.0, \"VT\": 0.3}}",
  "decision": "Action: Hold any allocation at pilot status and resolve the corporate fail before capital deployment. System decision: defer"
}
```

**Exact response:**

```json
{
  "concern": "The portfolio assumes a stable 6% net return while the corporate evidence flags heightened risk and a \"fail\" verdict for NVIDIA, creating a mismatch between assumed performance and underlying company risk.",
  "corporate_quote": "risk: heightened",
  "portfolio_quote": "effective BIL floor: 0.3",
  "verification": "Obtain the latest NVIDIA earnings, volatility metrics, and analyst risk ratings, then back‑test the portfolio's 6% return projection using those data and run a sensitivity analysis to see how the return changes under heightened risk scenarios."
}
```

**Codex check and disposition:** Reject the assertion of a *stable* 6% return: the default is a 6% net historical-return objective, and the reported approximately 6.07% is an estimate from the historical price sample, not a promise or stable projection. The quoted floor is a constraint, not evidence of the claimed return mismatch. The suggestion to back-test a portfolio projection using NVIDIA earnings and analyst ratings alone does not establish an appropriate return series or causal relationship; a valid scenario would need a defined transmission mechanism and portfolio-level data. Retain the broader concern that linking an individual issuer's screen to a diversified portfolio reserve requires a financial rationale.

As an exploratory check, Codex ran `allocation_search` on the same local prices with the 6% objective and zero annual cost, first with a 10% BIL floor and then with a 30% floor. Both returned 70% BIL and 30% VT, approximately 6.07% historical net return and 4.54% annualized volatility. Thus, for this input set, raising the floor does not change the selected allocation; it does change the stated constraint, and the corporate risk also changes the action rule. This is not a stress test or evidence of protection, and it is **not** the required Locked Changed-Input Record: no student-authored AI-off prediction and pre-run commit were made for this exploratory comparison.

**Student disposition**, polished from the student's stated reasoning with their request to reword it: “I reject the AI’s concern that the portfolio assumes a stable 6% return. The app uses 6% as a historical-return objective, not a guaranteed return. Although the AI quoted the evidence accurately, its interpretation did not follow from those quotations. The current analysis also does not establish whether the higher reserve requirement protects the portfolio, so that effect remains unverified.” The calculation comparison was performed by Codex; the record does not claim the student independently reran it.

### Live response and challenge

- **Student-reported time:** December 3, 2026, 12:31 p.m. America/Indianapolis, when the student reported that the call worked. This is a reported time, not a captured API timestamp.
- **Tool:** Purdue GenAI Studio through the app. The student reported the displayed model ID `gpt-oss:120b`; a more specific model version was not displayed in the supplied record.
- **Prompt and inputs:** The student supplied the following displayed prompt together with the model line, guard outcome, and response below. The app constructs this prompt in `ai_explanation.py::build_prompt`.

```text
Write a short committee-facing explanation of the supplied decision, the connection between corporate risk and the reserve, and an uncertainty. Use only the facts provided. Do not make new investment recommendations, invent facts, or include any numbers, numeric words, or dates. Historical results are not forecasts.
Facts:
{
  "company": "NVIDIA Corporation",
  "as_of": "2026-11-30",
  "verdicts": {
    "Buffett": "watch",
    "Graham": "pass",
    "Burry": "fail"
  },
  "corporate_risk": "heightened",
  "base_reserve_floor": 0.1,
  "effective_reserve_floor": 0.3,
  "portfolio_result": {
    "weights": {
      "BIL": 0.7,
      "IEF": 0.0,
      "LQD": 0.0,
      "VT": 0.3
    },
    "return": 0.060699596709372854,
    "volatility": 0.045418135325902644,
    "reserve_weight": 0.7,
    "gross_return": 0.060699596709372854,
    "net_return": 0.060699596709372854
  },
  "action": "Hold any allocation at pilot status and resolve the corporate fail before capital deployment.",
  "system_decision": "defer",
  "data_limitation": "This is a controlled snapshot for offline capstone integration. Refresh and document the source before a decision-use recommendation."
}
```
- **Reported guard outcome:** “Guard passed its limited checks. Independently verify every claim before use.” This is the student's reported app output, not an independent replay.
- **Response:** copied from the student's message; Markdown heading preserved:

> **Committee Explanation**
>
> The system decision is to defer further action. The recommended approach is to keep the current allocation at pilot status and to resolve the corporate failure before any capital is deployed.
>
> Corporate risk for NVIDIA Corporation is assessed as heightened. Because of this elevated risk, the reserve requirement has been moved from its base level to a higher effective level. The increased reserve acts as a buffer to protect the portfolio against the additional uncertainty associated with the company’s situation.
>
> An important uncertainty remains: the information used for this assessment is a controlled snapshot intended for offline integration. It must be refreshed and its source fully documented before it can be relied upon for any operational decision.

- **Check and disposition:** In the conversation, Codex compared the response with the app's risk classification, reserve-floor rule, action and system recommendation, and identified the “buffer to protect the portfolio” claim as unsupported by that rule alone. A guard pass does not validate the claim. The student supplied this explanation, reproduced as written: “The increased reserve acts as a buffer to protect the portfolio against the additional uncertainity with the company's situation. The system applies a higher BIL reserve requirement when the coporate screen reports a failure. The effect of this rule still needs to be validated.” The student acknowledges that the rule's effect needs validation; the protective effect and its financial rationale remain unverified, so the claim should be treated as a hypothesis until tested. The conversation does not establish that the student independently performed a separate test.
- **Other AI use:** OpenAI Codex assisted with app configuration, code, documentation and the above review during this project. Record the exposed model/version and interaction dates where available; the exact Codex model/version for prior interactions was not preserved. The student owns the final analysis and decision.

## Cross-component test

The active `data/corporate_snapshot_v2.json` changes Buffett watch to pass following the date-bounded SEC fallback-tag reconstruction in `screen_reconciliation.py`; the original snapshot is preserved. The full integrated result remains the same in the automated original/v2 comparison because Burry remains fail. This is AI-assisted work and not the required Locked Changed-Input Record. The student must independently review the sources, calculation and decision.

The automated test `tests/test_capstone_engine.py::test_corporate_fail_changes_shared_investment_input` verifies the material linkage: a corporate `fail` changes the BIL floor from 10% to 30%. An interface review also identified that a missing verdict could previously be treated as normal. The new `test_missing_or_unknown_corporate_verdict_blocks_decision` tests the repair: incomplete or unknown panel data now stops the integrated decision. See `docs/step-2-evidence-and-interface.md` for source limitations, expected contract, failure consequence and remaining checks. This code test is not the Locked Changed-Input Record or proof that the corporate facts are correct.

**Additional post-hoc sensitivity on refreshed prices:** `reserve_sensitivity.py` compares 10% and 30% floors across 6%, 8%, 9% and 10% historical-return objectives, a 0.50% additional-cost case and a 75% minimum floor. At the 9% objective, the 10% floor yields a 20% BIL / 80% VT candidate and the 30% floor yields no feasible grid mix; at the default 6% objective both select 65% BIL / 35% VT. The full assumptions, input hash and unrounded results are in `docs/reserve-sensitivity.md` and `data/reserve_sensitivity_results.json`; the prior result file is preserved as `data/reserve_sensitivity_results_original.json`. This Codex-assisted test is not the AI-off locked record, a backtest or evidence of an effective hedge.

**Static portfolio shocks:** `portfolio_stress.py` applies three explicit hypothetical sleeve-return scenarios to the active weights. At 65% BIL / 35% VT, the scenario impacts are −10.50%, −7.00% and −12.90%. The full inputs, arithmetic and limitations are in `docs/portfolio-stress.md`. These are assumptions, not forecasts or tested probabilities.

**In-sample rolling window:** `historical_stress.py` applies the selected 65/35 weights retrospectively with monthly rebalancing and no costs, finding a worst rolling 12-month return of −5.37% across 49 windows. The same full sample selected those weights, so this has look-ahead; it is not an out-of-sample performance claim.

**Refresh and workflow verification:** On December 4, Codex retrieved and saved four Yahoo chart responses and metadata, produced a 61-observation complete-month-period price file, and compared its values and hashes with the preserved responses. The refresh changed the default allocation and metrics, so prior student-reported output remains historical evidence, not the current default. The full 22-test suite passed, including a Streamlit test of manual AI review, mandatory human rationale, input-change invalidation, raw-price reconciliation, portfolio-shock arithmetic and rolling-return compounding. The saved sensitivity JSON matched a fresh run and AppTest displayed the refreshed default. These automated tests do not substitute for Allison's own independent review or a live current-input AI response.

After adding the sensitivity, Codex ran the full suite: **17 tests passed**. A fresh call to `run_sensitivity()` matched the saved JSON exactly. These checks reproduce the implemented model on the saved file; they do not independently validate the data or the reserve rule's economic rationale.

## Locked Changed-Input Record

# Locked Changed-Input Record — in progress

This record preserves the student's statements and reported outputs. **The pre-run commit remains unconfirmed.** The student reports that AI was off; the sequence has not been independently verified. Do not create a later commit and represent it as a pre-run commit. This record must ultimately be included in `docs/validation-and-ai-use.md`.

## Student's prediction, as shared

- **Name:** Allison Vinatieri
- **Student-reported prediction time:** December 3, 2026, 3:16 p.m. America/Indianapolis.
- **Input:** Base BIL reserve floor, `0.10` → `0.20` (10% → 20% of portfolio).
- **Prediction, reproduced as shared:** “I expect a decrease in expected return because my portfolio is allocating more money to a lower return asset. I expect the committee action to stay the same because increasing the BIL to 0.20 would make my portfolio more conservative.”
- **Student-reported pre-run chat evidence:** The student reports sharing the prediction in this chat at **3:16 p.m. on December 3, 2026**, before the test. Preserve the original chat and its timestamp for instructor review; this time is the student's report and has not been independently verified here.
- **Git history:** The first commit containing this file is `ce4b6b9b0db75b0943692a91d64021c785acdccc`, dated December 3, 2026 at 3:50:33 p.m. Indianapolis time. That is after the student-reported 3:20 p.m. test, so it is a **post-test commit**, not a pre-run commit. The instructor must decide whether the chat timestamp and this preserved record are acceptable alternative evidence.
- **AI-off sequence:** The student stated, “I had AI off.” The exact phases covered and sequence have not been independently verified.
- **Execution date/time and command:** The student reported December 3, 2026, 3:20 p.m. America/Indianapolis, and changing the control in the Streamlit app. The documented launch command is `python -m streamlit run capstone_app.py`; whether this exact command launched the tested session was not confirmed. The reported time has not been independently verified.

## Before and after — student-reported app output

Both captures reported **Snapshot: original**, cutoff 2026-11-30; NVDA Buffett `watch`, Graham `pass`, Burry `fail`; heightened corporate risk. This differs from the reconstructed v2 snapshot later prepared in the project and must not be represented as a v2 run.

| Displayed field | Before | After |
| --- | --- | --- |
| Base BIL reserve floor | 10% | 20% |
| Effective BIL reserve floor | 30% | 30% |
| Net historical return | 6.07% | 6.07% |
| Annualized volatility | 4.54% | 4.54% |
| BIL reserve weight | 70% | 70% |
| Portfolio action | Review / hold | Review / hold |
| System decision | DEFER | DEFER |
| Action text | Hold any allocation at pilot status and resolve the corporate fail before capital deployment. | Hold any allocation at pilot status and resolve the corporate fail before capital deployment. |

The student's captures did not include the complete allocation table, all mandate controls, or unrounded values. Do not infer or backfill them as observed evidence.

### Additional observation reported by the student

At a BIL floor of `0.75` (75%), the student reports that the app displayed: “No feasible allocation meets the active integrated constraints.” The exact other controls, full output, snapshot version and time for this additional observation were not supplied. It is a separate exploratory observation, not part of the original predicted `0.10` → `0.20` test, and does not establish the exact point at which feasibility changes.

## Student's reconciliation — to complete with AI closed

- **Student's explanation, as supplied after the test:** “I predicted that nothing would change and I am correct.”
- **Student's subsequent correction:** “the committe action stayed the same but I was wrong that expected return did not decrease.”
- **Student's explanation of the unchanged result:** “both stayed the same because increasing the bil reserve by 0.10 is not a significant enough change to affect the optimal portfolio.” This is the student's explanation; the captures show that the effective floor stayed at 30% despite the change in the base floor, and do not by themselves establish a general threshold for when a change is significant.
- **Comparison with preserved prediction:** The original prediction above expected the committee action to stay the same **and expected return to decrease**. The displayed action stayed the same, while displayed return stayed at 6.07%; the explanation's “nothing would change” does not capture the earlier return prediction. The student should reconcile that difference and explain the result in their own words.
- **Actual committee decision effect:** The student states that the committee action stayed the same and supplied the explanation above.
- **Source/assumption/interface checked and any failure diagnosis:** The captures show a 30% effective floor in both runs. Student to review the distinction between the base and effective floor and add any further diagnosis in their own words.

