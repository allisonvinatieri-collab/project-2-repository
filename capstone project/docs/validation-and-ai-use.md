# Validation and AI Use Record — Integrated Financial Analysis System

**AI announcement:** OpenAI Codex assisted with code, research and documentation; Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and decision. **Education, not investment advice.**

## Response to Project 2 feedback

The earlier submission did not preserve its original Yahoo response or retrieval timestamp; these cannot be reconstructed. The current capstone sample preserves the later raw responses and metadata, and excludes the month of retrieval. The prior CSV ends with a partial October observation and is retained as historical evidence, not used as the active capstone sample.

For the current capstone challenge, two separately generated outputs are preserved: the exact Codex prompt and response in `data/codex_current_prompt.txt` and `data/codex_current_challenge.json`, and the Purdue GenAI Studio `gpt-oss:120b` prompt and response in `data/ai-review-evidence-2026-12-04.json`. Both questioned the evidentiary support for the reserve rule. Codex focused on whether a 30% floor hedges NVIDIA exposure; the Purdue response conflated the floor with the selected BIL weight and suggested a comparison against a reserve methodology. The default 10% and 30% floor comparison selects the same allocation, so neither response establishes a protective effect. The outputs were generated separately; the Codex model version was not recorded, and the record does not establish that the underlying models were independent. The human disposition and assistance limitations are recorded below. A subsequent user-supplied ChatModel.ai comparison is documented below; the underlying model and provider are unverified.

Codex helped organize reproducible calculations and identify distinctions such as the reserve floor versus the selected weight. It also required checking: its quotation guard verifies format and quotations, not truth, and neither AI output establishes that the reserve is a hedge. The price-response hashes, an independently expressed return calculation, and the no-feasible-allocation behavior are checked in the local test suite. These observations document the work; my personal reflection and original Project 2 prompts cannot be reconstructed from missing evidence.

## December 9 forward-looking scenario

The hypothetical ten-year mandate and PGIM proxy mapping, full input conventions, 0.20% total cost assumption, downside cases and code are documented in `forward-mandate.md` and `forward_sensitivity.py`. The independent upper bound for the 30% floor is 5.88%, below the 6% target even before grid restrictions. A unit test checks that bound, the historical candidate's weighted return, the feasible lower-floor case and the two downside cases. PGIM's asset-class forecasts are not ETF forecasts, the cash estimate uses a different return convention, and the covariance remains historical. This analysis does not amend the preserved December 7 changed-input record or establish a real approved mandate.

## AI-proposed changed-input scenario workflow

`ai_scenario.py::generate_scenario` requests a structured, evidence-anchored proposal for one historical-model input. `validate_scenario` checks exact corporate and portfolio quotations, field types, finite values, allowed bounds and an actual input change. `make_scenario_record` requires a named model, access route, human accept/modify/reject decision and reasoning; an accepted or modified case reruns the deterministic engine and preserves before and after inputs and outputs. A rejected proposal has no alternate result. The same guard is used for the manual fallback. Changing the app's financial inputs invalidates the scenario record. The evidence export does not include the sidebar key. The checks do not establish the proposal's validity or suitability.

Automated tests cover malformed proposals, invalid bounds, unanchored quotations, missing human reasoning, accepted, modified, rejected and infeasible outcomes, manual fallback, input-change invalidation and a mocked provider. These are simulations. The live API proposal and modified test are documented below and preserved in `data/ai-scenario-evidence-2026-12-09.json`. The earlier Purdue challenge and December 7 locked record are separate. The AI proposal can alter the sensitivity case rather than only summarize an existing decision, but instructor confirmation of the load-bearing requirement remains outstanding.

## Reported AI-proposed scenario and modified test ? December 9, 2026

I supplied the displayed exact prompt and a proposal from the new scenario workflow. The proposal cited the Burry fail and 10% base floor, suggested increasing the base floor to 20%, and said this would test resilience. The app reported that its format, range and quotation checks passed. The original downloaded export identifies the API model as `gpt-oss:120b` and records the review timestamp as 2026-12-09 15:53:41 UTC. The quoted prompt and evidence include the current reconstructed snapshot, the 6% objective, zero additional cost and the refreshed-price SHA-256 `5b7b7047ff57435dd3b66e4d9f6111acbc7bf1bc1055888f181e17b768c2ae77`.

Codex explained that changing the base floor from 10% to 20% leaves the effective floor at 30%, and suggested modifying the test to 75%. I subsequently supplied the before-and-after display of a 75% base-floor run. The exported record confirms the disposition was `modify` and preserves the exact reasoning I entered. That reasoning followed the explanation and suggested wording provided by Codex, so this is an assisted review, not an unaided independent test.

| Field | Before | After |
| --- | --- | --- |
| Base / effective BIL minimum | 10% / 30% | 75% / 75% |
| Historical search | 65% BIL / 35% VT; 6.10% return; 5.28% volatility | No feasible allocation on the five-point grid |
| Portfolio action | Hold at pilot status and resolve corporate fail before capital deployment | Do not authorize an allocation; no mix meets the integrated mandate |
| System recommendation | Defer | Defer |

The proposed 20% floor would not isolate an effect of a higher effective floor because the corporate rule already imposes 30%. The modified 75% case demonstrates a change in feasibility under the fixed historical inputs; neither case establishes resilience or protection against NVIDIA risk. This scenario is separate from the December 7 Locked Changed-Input Record, from the forward-looking mandate check and from an independent two-system comparison. The downloaded export contains the exact prompt, raw response, model, disposition, reasoning and both results. Codex verified the response guard, exact proposal, prompt, evidence fingerprint and current price-file hash, and reproduced both before and after results. These checks verify consistency, not whether the AI concern is true. The export SHA-256 is `8f4f7bc10c42f67dff5b9ac88e8b7f5a43c22cd3cd99dcb13a3c1a0e4b6956ca`.

## Updated partner usability check ? December 9, 2026

I report that the same partner who previously performed the cold run tested the updated app. The partner reported 37 tests passed in 2.444 seconds, both sensitivity scripts produced the outputs supplied to me, the Streamlit server started, and the app opened with the expected default result. The supplied window and forward-sensitivity outputs match the documented current values: the full sample selects 65% BIL / 35% VT, the 36- and 48-month comparisons meet the proposed review threshold, the forward proxy candidate is 4.356%, and the 30% floor case is infeasible under the specified forward proxies. I report no errors and that the partner used their own API key. Their operating system and Python version were not re-reported for this run; the earlier record describes Windows and Python 3.14.7, but it is not independently confirmed that those details remained unchanged.

The partner supplied an AI proposal displayed as passing the format, range and quotation guard. It cited the unvalidated reserve rule and the 10% base floor, and proposed increasing the base floor to 20% to test the interaction. The supplied export identifies the API model as `gpt-oss:120b` and records the review at 2026-12-09 16:02:30 UTC; the exact generation time was not separately recorded. The displayed rationale needs correction: because the current fail already sets an effective 30% floor, changing the base floor from 10% to 20% does not tighten the effective constraint or show an effect on the allocation. The guard confirms structure and quotations, not the financial conclusion. I subsequently supplied the downloaded record at `data/partner-ai-scenario-evidence-2026-12-09.json`: it records a `modify` disposition, a 75% base floor, the entered rationale, and the expected change from the 65% BIL / 35% VT candidate to no feasible mix. Codex verified the proposal guard, prompt, evidence fingerprint, current price hash, and both results. The record was downloaded successfully; the report says there were no errors but does not establish whether instructions were confusing or help was needed. The 75% test and rationale were suggested by Codex, so this was assisted usability testing, not an independent financial judgment. The export SHA-256 is `56df5610d68e327a542831779c9593313df2d91982667b072fc2ff140d99b2dc`. This partner-reported usability check is not independent validation of the financial model.

## Comparison of two AI systems ? December 9, 2026

I report sending the same preserved scenario prompt through the free ChatModel.ai service at 11:09 a.m. America/Indianapolis. I initially described it as Claude and reported the label "Instant"; the underlying model and provider were not verified. My supplied prompt and response are recorded in `data/claude-scenario-comparison-2026-12-09.json`. The ChatModel.ai response is a user-supplied transcription stored as fields, not an independently captured raw provider export. The earlier Purdue GenAI Studio API response identifies `gpt-oss:120b` and is preserved in `data/ai-scenario-evidence-2026-12-09.json`. The services are separate, but the underlying ChatModel.ai model and provider are unverified, so model or provider independence is not established.

Both responses identified the experimental reserve rule as a concern and proposed changing the base BIL floor, but Purdue suggested **20%** and ChatModel.ai **25%**. Both proposed values are below the existing **30% effective floor** and therefore leave the effective constraint unchanged when the corporate panel contains a fail. Both responses passed the scenario guard when checked against the saved evidence; exact quotations and valid bounds do not show that a test is decision-relevant. The second response's concern was cautiously framed as testing sensitivity, not as a claim that the allocation would definitely change. Purdue's rationale suggested testing whether a higher floor improves resilience; neither the unchanged floor nor a single historical optimization tests or establishes resilience.

Codex independently reran the deterministic model at the ChatModel.ai-proposed 25% base floor: the effective floor remained 30%, the selected mix remained **65% BIL / 35% VT**, the historical return and volatility remained **6.10% / 5.28%**, and the portfolio action and system recommendation remained unchanged. The input recorded as the base floor did change. The parallel 20% Purdue proposal also leaves the effective floor and results unchanged. My later 75% modification changed the effective floor and made the historical search infeasible; that modification was suggested by Codex and is not an unaided personal prediction or evidence of protection. This comparison documents differences and a reproducible financial check; it does not show that either model independently validated the reserve rule.

## Claude Sonnet and Purdue scenario comparison ? December 9, 2026

I report submitting the same scenario prompt to Claude using **Sonnet 5.5 Medium** at 11:15 a.m. America/Indianapolis. My supplied response and the preserved prompt are in `data/claude-sonnet-scenario-comparison-2026-12-09.json`; the response is user-supplied text, not an independently obtained provider export. The comparison uses the earlier preserved Purdue GenAI Studio API response from OpenAI `gpt-oss:120b` in `data/ai-scenario-evidence-2026-12-09.json`. These are separately accessed services with reported models from different providers; the Claude model label and response were reported by me, not independently verified.

Both responses raise the unvalidated reserve rule and propose increasing the **base BIL floor from 10% to 20%**. Claude highlights the difference between the 30% effective floor and 65% selected BIL weight; it says an unchanged allocation could indicate other constraints drive the result. The exact role of individual constraints cannot be established by this one change. Both proposals pass the structured response and exact-quotation guard; neither guard evaluates the financial reasoning.

Codex reran the historical engine at both base floors. With a corporate fail, **the effective floor remains 30% in both cases**, and the search returns **65% BIL / 35% VT**, 6.10% historical return and 5.28% historical volatility. The portfolio action remains pilot review and the system recommendation remains defer. The base input itself changes. Consequently, this comparison shows that changing the base floor within the fail-imposed minimum does not alter this search; it does not isolate the effect of the 30% rule, determine the role of every other constraint, or establish a hedge. My later 75% modified scenario produced no feasible allocation, but Codex suggested that modification and wording; it is not an unaided prediction.

The earlier ChatModel.ai response is retained separately as a third, user-reported service comparison; its underlying model and provider remain unknown. This comparison records the outputs and Codex's independent computational check rather than claiming an unaided personal calculation.

## Reuse disclosure

- Corporate component reused: `Lab_19_panel_workbook.md` and its SEC EDGAR panel evidence.
- Investment component reused: `Lab_15_portfolio.py`, `Lab_15_prices.csv`, and the Project 2 constrained-search logic.
- Integration: a corporate panel `fail` increases the BIL reserve constraint used by the investment search.
- The active price sample was refreshed on December 4, 2026; see `docs/price-data-card.md` and `data/price_refresh/metadata.json`. Earlier records below preserve the actual previous sample, prompts and results and must not be rewritten as if they used the new data.

## Required AI component

`ai_explanation.py::generate_explanation` sends the decision facts and a prompt to Purdue GenAI Studio to draft a natural-language committee explanation. `build_prompt` exposes the request; `validate_explanation` rejects digit characters, selected number words, links, markup, empty or overly long outputs. This guard does not establish semantic accuracy, detect every number expressed in words, or ensure the model preserves the decision; a human must check all claims and omissions. The deterministic engine remains authoritative. A self-reported live response, its displayed model ID, and its prompt are preserved below. The explanation is optional and does not determine the allocation; its sufficiency as a load-bearing AI component is not established.

## Challenged AI output

### Cross-component challenge feature — live response and check

`ai_evidence_review.py::generate_review` requests a possible contradiction or missing assumption across corporate and portfolio evidence. The app displays the exact prompt before sending it. The output must be a four-field JSON object and include exact quotations from both evidence fields; `validate_review` rejects malformed responses and mismatched or short quotations. `review_workflow.py` requires a guard-passing challenge, human accept/qualify/reject disposition and written check rationale before exporting a review-evidence record. A fingerprint ties the record to current evidence and changing the inputs invalidates the session's review. The underlying calculation remains visible and the system remains deferred. The manual fallback uses the same guard. These checks do not prove a concern is true, establish causation, or detect every unsupported claim. I supplied a current-input live review below; whether this feature satisfies the course's load-bearing requirement remains unconfirmed.

**Current-input Codex challenge:** The exact prompt and Codex-authored JSON are preserved in `data/codex_current_prompt.txt` and `data/codex_current_challenge.json`, with the quote/format guard result and Codex's source comparison in `docs/current-ai-challenge.md`. This separate challenge was not a live Purdue API response. The subsequent live Purdue review is recorded below; do not treat a passing quotation guard as validation of a claim.

### Current-input live Purdue review — December 4, 2026

The downloaded app record is preserved in `data/ai-review-evidence-2026-12-04.json`, including the exact prompt, raw response, model `gpt-oss:120b`, `api` route, UTC timestamp `2026-12-04T20:35:14.558470+00:00`, evidence and disposition. Codex verified that the record's evidence fingerprint, input values and prompt match the current default and that its raw response passes the format and exact-quotation guard. These checks do not establish the model's semantic accuracy.

**AI concern:** The model described the 65% reserve weight and an unvalidated experimental rule as an unsupported assumption, and characterized the rule as a source of heightened risk. It suggested comparing performance with and without the weight against a defined reserve methodology. The exact response is in the JSON file.

**My disposition: qualify.** I wrote: “I agree that the rule needs validation but the AI should distinguish the 30% from the 65% selected weight and should not say the rule itself caused the corporate-risk classification.” The app uses 30% as the minimum floor, selected 65% BIL in this default run, and classifies corporate risk as heightened because a screen verdict is `fail`. At the 6% objective, the documented 10% and 30% floor searches select the same allocation; that does not prove a hedge. See `docs/reserve-sensitivity.md` and `docs/portfolio-stress.md`.

**Assistance disclosure:** Before submitting my rationale, I asked Codex to explain “qualify”; Codex explained the floor/weight and classification distinctions and suggested where to check them. My disposition and wording above are my reported review, but the conversation does not establish an additional unaided independent calculation. The app's success message records the review, not approval of the system or validation of the reserve.

### API failure and fallback checks

Automated tests use simulated responses to check missing-key handling without an outbound request, timeouts, an HTTP 401 without exposing the key or response body, null responses, malformed JSON and mismatched evidence quotes. These are simulations, not evidence of a live provider outage. I previously reported the app's missing-key message, then successfully configured a live call. When the API fails, the README describes the brief's manual fallback: preserve the exact prompt, tool/model, pasted response, checks and personal disposition. A manual fallback has not been performed or validated in this project. No fallback is automatically substituted into the app.

On December 3, 2026, Codex ran the 16-test local unit suite successfully and used Streamlit's `AppTest` to load the app: no app exceptions were reported and both AI buttons appeared. This is not a clean-environment or classmate cold run, nor an independent personal verification of the code.

Before the December 4 price refresh, Codex reran the then-current 16 unit tests successfully and loaded the app with Streamlit AppTest. It reported no app exceptions and displayed DEFER, 6.07% historical net return, 4.54% annualized volatility and 70% BIL, consistent with the output record at that time. These are historical test results for the prior sample, not the current default, a new live API call or a separate classmate review.

### Classmate README cold run

I reported that on December 3, 2026, a classmate followed the README, installed dependencies in a clean environment, ran the tests, started the app, reached it and found the output. The classmate used Windows, VS Code and Python 3.14.7, and tested the AI feature with their own API key. I reported that the local run took about two minutes to load and the PowerShell run took about 15 seconds. The precise timing boundaries were not supplied. The classmate used the README's local and PowerShell commands and needed no fixes; specific errors or confusing instructions were not discussed. This is my account of the review; no separate reviewer log was supplied. A separate executed engine result was later captured in `docs/visible-output.md`; this classmate review did not independently verify that later artifact.

The classmate reviewed the version **before** the later refreshed prices, stress features and human-review workflow.

**December 7, 2026 current-version cold run:** I report that a classmate followed the README on their own computer. The classmate reported 22 tests passed and the Streamlit server started; they opened and used the app without errors, found no confusing README instructions, and confirmed the default output matched 65% BIL / 35% VT, approximately 6.10% historical return, 5.28% volatility, and DEFER. The classmate restarted the app with their own API key and tested the AI features successfully. I supplied the resulting prompts and responses described below. The reviewer’s operating system, exact generation time and any review export were not supplied. These results are self-reported usability evidence; they do not independently validate the financial assumptions, AI interpretations, or load-bearing status.

### Additional AI outputs supplied December 7

**Post-change live AI responses, December 7:** I report that the classmate ran all 23 tests successfully and confirmed the new floor-comparison display showed 65% BIL / 35% VT in both default cases. I supplied the classmate's Streamlit startup and two outputs with the revised prompts, displayed model `gpt-oss:120b`, and guard-pass notices. The pasted output confirms the revised prompt reached the model; it does not include the full raw JSON response or a completed human-review record. The app displayed that committee review evidence remained incomplete. Exact response excerpts and checks follow; the complete raw response was not preserved.

- The challenge asserted that the portfolio “treats the experimental reserve rule as validated” and suggested fixing the BIL allocation at 30% and comparing return and volatility. **Technical check:** The project explicitly labels the rule unvalidated and defers decision use, so the asserted validation is unsupported. Fixing an allocation at 30% is a different constraint from setting a 30% minimum; it may be a separate scenario but does not establish the cause or justification of the selected 65%. The saved like-for-like 10% versus 30% floor sensitivity selects the same 65% BIL / 35% VT candidate under the default inputs. The output's exact quotation checks do not verify the interpretation. Suggested disposition: reject the unsupported assertion and qualify the proposed check; my own independent disposition remains to be recorded.
- The explanation said the committee “has chosen to defer implementation,” that the current pilot allocation should stay unchanged, and that the floor acts as a safeguard that insulates part of the portfolio. **Technical check:** The evidence provides a proposed action and deferred system recommendation, not a recorded committee decision or an existing pilot allocation. It does not establish insulation or validate the rule as protection. The experimental and reconstructed-data qualifications are consistent with the supplied facts. Suggested disposition: reject or correct the unsupported claims; my own independent disposition remains to be recorded.

These responses show the prompt wording alone did not prevent the recurring errors. The format and quotation guards are not semantic checks; both outputs require human review. They do not establish that the reserve floor is a validated hedge, and no automatic approval is implied.

After the initial classmate test, Codex revised the AI prompts to distinguish the reserve minimum from the selected weight and added an on-screen comparison of the base and effective floors. A Streamlit test confirms that the default comparison reports the same allocation; all 23 local tests passed. The classmate subsequently ran the 23 tests, checked the comparison, and generated new live responses, as documented above. The prompts reduce a known ambiguity but cannot guarantee accurate AI reasoning. I stated that the AI feature is load-bearing; the available record does not independently establish an instructor ruling.

I supplied the current-input challenge and explanation prompts and displayed outputs, labeled model `gpt-oss:120b`, and confirmed that my classmate generated both through the app's API after restarting with their own key; the manual fallback was not used. The exact generation time and any human review export were not supplied. The displayed challenge guard reported format and exact-quote checks passed; the explanation guard also reported its limited checks passed. Neither guard establishes financial accuracy.

- **Challenge:** The model characterized the observed 65% reserve weight as implicitly assuming the reserve rule is valid, and suggested an independent historical backtest across NVIDIA and comparable firms. The source quotations supplied were `The reserve rule is experimental and remains unvalidated.` and `"reserve_weight": 0.65`. The 65% observed weight alone does not establish that the 30% minimum caused that weight or that the model assumes the rule is validated. The existing sensitivity shows the same 65% weight at both 10% and 30% floors for the default case. The proposed backtest would require a defined counterfactual, decision criteria, point-in-time data, and out-of-sample design; no such test is shown. **Provisional technical disposition: qualify the unvalidated-rule concern and reject the inference from the 65% weight alone.** I have not recorded an independent disposition for this output.
- **Explanation:** The response said the higher reserve requirement was “prompting a larger portion of the portfolio” to be held in short-term instruments. The default floor comparison does not support that causal claim: the allocation is unchanged. It also said the committee had opted to defer deployment for the NVIDIA position, whereas the supplied action is a pilot-only portfolio allocation and a deferred system-use decision; a completed committee decision and an NVIDIA position are not established. **Provisional technical disposition: reject or correct these claims.** The experimental rule and reconstructed-data limitation are supported by the supplied facts, subject to source verification. I have not recorded an independent disposition for this output.

**Ownership confirmation:** I confirmed that I can explain the calculations, experimental reserve rule, AI guard's limitations and reason the system recommends deferral. This is my self-report; it does not constitute a separate recorded demonstration.

**Live record:** I supplied the following prompt and response on December 3, 2026; exact call time was not supplied. Displayed model: `gpt-oss:120b`. The app reported that format and source-quote checks passed, and warned the concern was unverified.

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

As an exploratory check, Codex ran `allocation_search` on the same local prices with the 6% objective and zero annual cost, first with a 10% BIL floor and then with a 30% floor. Both returned 70% BIL and 30% VT, approximately 6.07% historical net return and 4.54% annualized volatility. Thus, for this input set, raising the floor does not change the selected allocation; it does change the stated constraint, and the corporate risk also changes the action rule. This is not a stress test or evidence of protection, and it is **not** the required Locked Changed-Input Record: no human-authored AI-off prediction and pre-run commit were made for this exploratory comparison.

**My disposition**, polished from my stated reasoning at my request for help with wording: “I reject the AI’s concern that the portfolio assumes a stable 6% return. The app uses 6% as a historical-return objective, not a guaranteed return. Although the AI quoted the evidence accurately, its interpretation did not follow from those quotations. The current analysis also does not establish whether the higher reserve requirement protects the portfolio, so that effect remains unverified.” The calculation comparison was performed by Codex; the record does not claim I independently reran it.

### Live response and challenge

- **Self-reported time:** December 3, 2026, 12:31 p.m. America/Indianapolis, when I reported that the call worked. This is a reported time, not a captured API timestamp.
- **Tool:** Purdue GenAI Studio through the app. I reported the displayed model ID `gpt-oss:120b`; a more specific model version was not displayed in the supplied record.
- **Prompt and inputs:** I supplied the following displayed prompt together with the model line, guard outcome, and response below. The app constructs this prompt in `ai_explanation.py::build_prompt`.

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
- **Reported guard outcome:** “Guard passed its limited checks. Independently verify every claim before use.” This is my reported app output, not an independent replay.
- **Response:** copied from my message; Markdown heading preserved:

> **Committee Explanation**
>
> The system decision is to defer further action. The recommended approach is to keep the current allocation at pilot status and to resolve the corporate failure before any capital is deployed.
>
> Corporate risk for NVIDIA Corporation is assessed as heightened. Because of this elevated risk, the reserve requirement has been moved from its base level to a higher effective level. The increased reserve acts as a buffer to protect the portfolio against the additional uncertainty associated with the company’s situation.
>
> An important uncertainty remains: the information used for this assessment is a controlled snapshot intended for offline integration. It must be refreshed and its source fully documented before it can be relied upon for any operational decision.

- **Check and disposition:** In the conversation, Codex compared the response with the app's risk classification, reserve-floor rule, action and system recommendation, and identified the “buffer to protect the portfolio” claim as unsupported by that rule alone. A guard pass does not validate the claim. I supplied this explanation, reproduced as written: “The increased reserve acts as a buffer to protect the portfolio against the additional uncertainity with the company's situation. The system applies a higher BIL reserve requirement when the coporate screen reports a failure. The effect of this rule still needs to be validated.” I acknowledge that the rule's effect needs validation; the protective effect and its financial rationale remain unverified, so the claim should be treated as a hypothesis until tested. The conversation does not establish that I independently performed a separate test.
- **Other AI use:** OpenAI Codex assisted with app configuration, code, documentation and the above review during this project. The exact Codex model/version for prior interactions was not preserved. I own the final analysis and decision.

## Cross-component test

The active `data/corporate_snapshot_v2.json` changes Buffett watch to pass following the date-bounded SEC fallback-tag reconstruction in `screen_reconciliation.py`; the original snapshot is preserved. The full integrated result remains the same in the automated original/v2 comparison because Burry remains fail. This is AI-assisted work and not the required Locked Changed-Input Record. The sources, calculation and decision still require independent review.

The automated test `tests/test_capstone_engine.py::test_corporate_fail_changes_shared_investment_input` verifies the material linkage: a corporate `fail` changes the BIL floor from 10% to 30%. An interface review also identified that a missing verdict could previously be treated as normal. The new `test_missing_or_unknown_corporate_verdict_blocks_decision` tests the repair: incomplete or unknown panel data now stops the integrated decision. See `docs/step-2-evidence-and-interface.md` for source limitations, expected contract, failure consequence and remaining checks. This code test is not the Locked Changed-Input Record or proof that the corporate facts are correct.

**Additional post-hoc sensitivity on refreshed prices:** `reserve_sensitivity.py` compares 10% and 30% floors across 6%, 8%, 9% and 10% historical-return objectives, a 0.50% additional-cost case and a 75% minimum floor. At the 9% objective, the 10% floor yields a 20% BIL / 80% VT candidate and the 30% floor yields no feasible grid mix; at the default 6% objective both select 65% BIL / 35% VT. The full assumptions, input hash and unrounded results are in `docs/reserve-sensitivity.md` and `data/reserve_sensitivity_results.json`; the prior result file is preserved as `data/reserve_sensitivity_results_original.json`. This Codex-assisted test is not the AI-off locked record, a backtest or evidence of an effective hedge.

**Static portfolio shocks:** `portfolio_stress.py` applies three explicit hypothetical sleeve-return scenarios to the active weights. At 65% BIL / 35% VT, the scenario impacts are −10.50%, −7.00% and −12.90%. The full inputs, arithmetic and limitations are in `docs/portfolio-stress.md`. These are assumptions, not forecasts or tested probabilities.

**In-sample rolling window:** `historical_stress.py` applies the selected 65/35 weights retrospectively with monthly rebalancing and no costs, finding a worst rolling 12-month return of −5.37% across 49 windows. The same full sample selected those weights, so this has look-ahead; it is not an out-of-sample performance claim.

**Refresh and workflow verification:** On December 4, Codex retrieved and saved four Yahoo chart responses and metadata, produced a 61-observation complete-month-period price file, and compared its values and hashes with the preserved responses. The refresh changed the default allocation and metrics, so prior self-reported output remains historical evidence, not the current default. The full 22-test suite passed, including a Streamlit test of manual AI review, mandatory human rationale, input-change invalidation, raw-price reconciliation, portfolio-shock arithmetic and rolling-return compounding. The saved sensitivity JSON matched a fresh run and AppTest displayed the refreshed default. These automated tests do not substitute for my own independent review or a live current-input AI response.

After adding the sensitivity, Codex ran the full suite: **17 tests passed**. A fresh call to `run_sensitivity()` matched the saved JSON exactly. These checks reproduce the implemented model on the saved file; they do not independently validate the data or the reserve rule's economic rationale.

## Baseline comparison and monitoring — December 7

**Sidebar API key:** A masked Purdue GenAI Studio key input was added after the earlier classmate cold run. An automated Streamlit test with a mocked provider confirms that the key is passed to both AI features and omitted from the downloaded review-record content. I report that the classmate entered their own key in the new sidebar field and generated both live AI outputs. A user should enter a key only on a trusted server.

**Updated classmate check, December 7:** I report that all 25 tests passed, Streamlit started, the floor comparison displayed that both floors selected the same allocation, and the classmate saw the baseline comparison table. The table's individual values were not supplied as part of the classmate's report. I report that the classmate entered their own API key in the new sidebar field. The classmate supplied live challenge and explanation outputs displayed under model `gpt-oss:120b`; the app reported its limited guards passed. The classmate's run is usability evidence, not independent financial validation. The app said committee review evidence remained incomplete for this particular challenge; my separate earlier AI disposition remains documented above.

The new challenge said the portfolio's allocation depends on the experimental reserve rule and recommended comparing against a historically validated liquidity-buffer methodology. The rule is indeed unvalidated, but the default floor comparison does not establish that changing the floor changed this allocation. A proposed historical comparison would need a specific documented methodology, data, assumptions and out-of-sample design; the response supplies no source establishing a validated alternative. The explanation correctly describes a floor as a minimum and the rule as experimental, but says the committee already chose to defer deployment and refers to an existing unchanged pilot allocation; the supplied facts describe a recommendation and do not establish those prior actions. Calling the floor a safeguard does not establish protection. These are Codex-assisted checks, not a new independent personal disposition; neither guard establishes semantic truth.

Codex added `capstone_engine.py::baseline_comparison` using the same saved adjusted prices, arithmetic annualization, covariance convention and additional-cost assumption as the constrained search. It compares equal-weight and inverse-volatility reference portfolios with the current return objective and effective BIL floor; reference weights are not forced onto the five-percentage-point grid. With default inputs, equal weight produces 3.15% historical net return and 7.50% volatility and fails both constraints; inverse volatility produces 3.49% and 1.30%, meets the floor and fails the objective. The candidate produces 6.10% and 5.28% and meets both. These are in-sample comparisons, not forecasts or advice. The suite checks baseline weights, floor status, cost treatment and the app; they do not validate the reserve rule. A proposed month-end review, five-business-day response and 20-percentage-point window-change trigger are governance assumptions, not committee-approved limits. I report that the updated classmate test produced 25 passing tests and the baseline table was visible; the classmate's individual table values were not supplied.

## Locked Changed-Input Record - main submission version

This first-person presentation is the main record for review. It preserves my reported prediction, commit, run results, reconciliation and quotations while clarifying the narrative. The separately preserved [`data/locked-changed-input-record.md`](../data/locked-changed-input-record.md) is the original historical record; its third-person labels reflect its earlier presentation. The pre-run prediction commit establishes when the prediction was committed, not that every later observation existed at that time.

### December 7, 2026

## My prediction, as shared
- **Name:** Allison Vinatieri
- **Self-reported prediction time:** December 7, 2026, 12:00 p.m., America/Indianapolis.
- **Input:** Base BIL reserve floor, `0.10` → `0.20` (10% → 20% of portfolio).
- **Prediction, reproduced as shared:** “I expect a decrease in expected return because my portfolio is allocating more money to a lower return asset. I expect the committee action to stay the same because increasing the BIL to 0.20 would make my portfolio more conservative.”
- **Pre-run prediction commit:** `3bf018d09aefed680bd863bdfd487eb19040e008`, committed December 7, 2026, at 12:06:12 p.m. America/Indianapolis and pushed to GitHub. I reported running the test afterward at 12:08 p.m.; the exact run seconds were not recorded.
- **AI-off sequence:** I stated, “I had AI off.”
- **Execution date/time and command:** I reported changing the control in the Streamlit app at 12:08 p.m. America/Indianapolis after committing the prediction. The documented launch command is `python -m streamlit run capstone_app.py`.
## Before and after — self-reported app output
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
| Action text | Hold any allocation at pilot status and resolve the corporate fail before capital deployment. | Hold any allocation at pilot status and resolve the corporate fail before capital deployment.
### Additional observation I reported
At a BIL floor of `0.75` (75%), I reported that the app displayed: “No feasible allocation meets the active integrated constraints.” The exact other controls, full output, snapshot version and time for this additional observation were not supplied. It is a separate exploratory observation, not part of the original predicted `0.10` → `0.20` test, and does not establish the exact point at which feasibility changes.
## My reported reconciliation
- **My explanation, as supplied after the test:** “I predicted that nothing would change and I am correct.”
- **My subsequent correction:** “the committee action stayed the same but I was wrong that expected return did not decrease.”
- **My explanation of the unchanged result:** “Both stayed the same because increasing the BIL reserve by 0.10 is not a significant enough change to affect the optimal portfolio.” This is my explanation; the captures show that the effective floor stayed at 30% despite the change in the base floor, and do not by themselves establish a general threshold for when a change is significant.
- **Comparison with preserved prediction:** The original prediction above expected the committee action to stay the same **and expected return to decrease**. The displayed action stayed the same, while displayed return stayed at 6.07%; the explanation's “nothing would change” does not capture the earlier return prediction. I reported that the return did not decrease, contrary to the original prediction.
- **Actual committee decision effect:** I stated that the committee action stayed the same and supplied the explanation above.
- **Source/assumption/interface checked and any failure diagnosis:** The captures show a 30% effective floor in both runs. The effective floor remained at 30%, explaining why this base-floor change did not alter the search constraint.
