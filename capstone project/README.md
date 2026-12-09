# Capstone — Integrated Financial Analysis System

**AI announcement:** OpenAI Codex assisted with code, research and documentation; Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and decision. **Education, not investment advice.**

This folder contains the capstone prototype. It reuses the copied corporate
finance evidence from `Lab_19_panel_workbook.md` and the investment-management
engine in `Lab_15_portfolio.py`; it does not create a third finance system.

## Decision and integration

The system is designed for an investment committee deciding whether to approve
a portfolio decision-support workflow. The corporate component reads a
documented company-screen snapshot. A corporate `fail` changes the investment
component's minimum BIL reserve floor from its base value to the heightened-risk
floor. The investment engine then re-runs its constrained allocation search.

The first committee recommendation is the portfolio action. The second is
whether to approve, revise, defer, or reject this system for decision use.
The system defaults to **defer decision use** until the outstanding capstone
evidence in `docs/validation-and-ai-use.md` is completed.

The classroom mandate uses a one-year measurement horizon and a 6% annualized historical-return threshold, with a 10% minimum BIL floor that rises to 30% when a corporate screen fails. The 6% and 10% figures are inherited illustrative inputs; their original selection was not documented and neither is calibrated to a client's liabilities or liquidity needs. The measurement horizon is not an approved investment holding period. The committee must approve the horizon, target, liquidity requirements and risk budget before deployment; see the decision memo.

A separate fictional ten-year endowment mandate now gives the 6% hurdle and 10% starting floor an explicit prospective rationale. Under dated PGIM forward-looking asset-class proxies, the historical candidate estimates to 4.36% after assumed expenses and no allocation reaches 6% with a 30% floor. These are approximate scenario results, not validated investor inputs or compound-return forecasts. See `docs/forward-mandate.md`; the app keeps the historical calculation and forward check distinct.

## Run locally

From this folder, using Python 3.14.7 (the version used in the recorded Windows cold run):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python window_sensitivity.py
python forward_sensitivity.py
streamlit run capstone_app.py
```

On macOS or Linux, use `python3 -m venv .venv`, then `source .venv/bin/activate`; install and run with the same pip, unittest and Streamlit commands above.

The financial calculations run without an API key. To use either AI feature,
create a key in Purdue GenAI Studio under Settings > Account > API Keys. Start
the app and enter your key in the masked **API key** field under **Purdue GenAI
Studio** in the sidebar. Clear the field when finished. The key is used for the
browser session and is not included in downloaded review evidence; keep it off
screen while recording. Use this field only when running the app on a computer
and server you trust.

Alternatively, set the key in the PowerShell window before starting Streamlit:

```powershell
$key = Read-Host 'Purdue GenAI Studio API key' -AsSecureString
$env:GENAI_API_KEY = [System.Net.NetworkCredential]::new('', $key).Password
$env:GENAI_MODEL = 'gpt-oss:120b'
streamlit run capstone_app.py
```

Choose a different `GENAI_MODEL` if that model is unavailable to your account; see
[Purdue's API instructions](https://docs.rcac.purdue.edu/services/genai/api/).
Restart Streamlit from that same window if it was already running. The environment
variable lasts only for that shell session. The sidebar key takes precedence if
both are provided. Do not commit or share a key. `.env.example` lists variable names;
the app does not automatically load `.env` files. The prompt sends the displayed
snapshot and computed decision to Purdue when you click Generate; review it first.
The guard rejects numerical claims, links and markup, but cannot verify meaning or
omissions. Independently review every response and retain a challenged case.

In the app, open **Compare the base and effective BIL floors** and select **Run
floor comparison** to see both allocations under the same current objective,
cost and price sample. A floor is a minimum, not the selected BIL weight. This
comparison does not validate the rule or establish a hedge.

The **Compare portfolio baselines** table evaluates equal-weight and
inverse-volatility reference portfolios against the current objective and
effective floor using the same price sample and cost assumption. The reference
weights are unconstrained and are not rounded to the five-point search grid.
The proposed monitoring schedule and triggers are classroom governance
assumptions, not committee-approved limits or trading instructions.

## Repository map

| Location | Purpose |
| --- | --- |
| `capstone_app.py` | Streamlit committee-facing app. |
| `capstone_engine.py` | Cross-component rule and portfolio search. |
| `ai_explanation.py` | Purdue API request, prompt, and limited output guard. |
| `ai_evidence_review.py` | AI cross-component challenge and exact-quote/format guard. |
| `ai_scenario.py` | Bounded AI-proposed input change, human disposition, deterministic rerun and evidence export. |
| `Lab_15_portfolio.py`, `lab_14_portfolio.py`, `Lab_15_prices.csv` | Reused investment engine, calculation dependency and preserved original price sample. |
| `refresh_prices.py`, `data/price_refresh/` | Refreshed complete-month-period sample, raw Yahoo responses and retrieval metadata. |
| `Lab_19_panel_workbook.md` | Copied corporate screen evidence. |
| `data/corporate_snapshot.json` | Preserved original Lab 19 snapshot. |
| `data/corporate_snapshot_v2.json` | Active reconstructed snapshot using date-bounded tag audit. |
| `screen_reconciliation.py`, `data/nvda_capex_tag_audit.json` | Reproducible Buffett reconstruction and SEC tag evidence. |
| `reserve_sensitivity.py`, `docs/reserve-sensitivity.md` | Reproducible post-hoc reserve and mandate comparisons; not the locked test. |
| `forward_sensitivity.py`, `docs/forward-mandate.md` | Hypothetical endowment mandate and dated forward-return scenario. |
| `window_sensitivity.py` | Reproduce the overlapping 24-, 36-, 48- and 60-month searches and review trigger. |
| `portfolio_stress.py`, `historical_stress.py`, `docs/portfolio-stress.md` | Hypothetical sleeve shocks and a clearly labeled in-sample rolling-window illustration. |
| `review_workflow.py` | Input-bound AI challenge, human disposition and evidence export. |
| `docs/validation-and-ai-use.md` | Main first-person Locked Changed-Input Record and validation evidence. |
| `data/locked-changed-input-record.md` | Original historical record, preserved for traceability. |
| `tests/test_capstone_engine.py` | Cross-component and reproducibility tests. |
| `docs/` | Required capstone evidence and video-planning files. |
| `docs/course-requirements-and-inventory.md` | Course requirements, remaining work, and source-file inventory. |
| `docs/transcript-video-1.txt`, `docs/transcript-video-2.txt`, `docs/transcript-video-3.txt` | Transcripts for the recorded videos. |
| `docs/pre-recording-audit.md` | Course-requirement review, verification and remaining instructor questions. |

## AI-proposed sensitivity scenario

In the app, open **AI-proposed scenario for human review** and inspect the exact prompt and evidence. Generate a proposal or use the manual fallback with an identified tool and the exact response. The guard accepts only one supported parameter (objective, base BIL floor, or annual cost), a changed finite value within the displayed range, and exact quotations from both evidence fields. A passing guard does not prove that the concern or value is financially sound.

Select accept, modify, or reject and enter your independent reasoning. Accept or modify runs the deterministic historical engine with the approved input and shows the before and after inputs, allocations and actions, including no feasible mix. Reject records the disposition without an alternate run. Download the evidence record; it contains the exact prompt, response, model, inputs, disposition and results but no API key. Changing financial inputs invalidates the review. The original result, forward-looking case and deferred decision remain distinct. This feature is designed to make an AI-generated scenario material to the analysis; instructor acceptance of the course's load-bearing requirement remains unconfirmed. No live scenario output or human review is claimed until actually generated and saved.

## Data and known limitations

The original controlled NVDA snapshot records Buffett `watch`, Graham `pass`,
Burry `fail`. The active reconstructed v2 changes Buffett to `pass` after the
date-bounded SEC tag audit; the original historical run was not preserved and
the reconstruction is not a fresh current screen. See
`docs/step-2-evidence-and-interface.md`. The
investment engine uses the refreshed monthly adjusted-price sample for BIL, IEF,
LQD and VT, retrieved December 4, 2026, with the current month excluded. Raw
provider responses and limitations are documented in `docs/price-data-card.md`.
Historical estimates are not forecasts.

I supplied a GenAI Studio prompt, displayed model and response;
these and a preliminary challenge are preserved in `docs/validation-and-ai-use.md`.
The record also includes my reported time and explanation; the
protective effect of the reserve rule still needs independent validation.

The **AI cross-component challenge** asks for a potential contradiction or
missing assumption grounded in both components. Expand the prompt to see the
data sent, then select **Review the evidence**. The review record requires a
guard-passing challenge, your accept/qualify/reject disposition and your own
independent check; download the record to preserve it. Changing the financial
inputs invalidates the session's prior review. The guard checks response format
and exact quotations, not the truth of the concern. The current-input live
response and my qualified disposition are preserved in
`data/ai-review-evidence-2026-12-04.json` and `docs/validation-and-ai-use.md`.

If the API fails, the course brief permits a manual protocol: copy the exact
displayed prompt into an available permitted AI tool, preserve the tool/model,
date, exact prompt and pasted response, and independently validate its claims
and source quotations. Record the failure, checks and your disposition in the
validation record. The manual result remains unverified until reviewed.

The recorded videos and supplied transcripts are indexed in `docs/brightspace-manifest.md`. Verify their content and accessibility against the final submission version.
