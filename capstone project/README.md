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

## Run locally

From this folder, using Python 3.14.7 (the version used in the recorded Windows cold run):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
streamlit run capstone_app.py
```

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
| `Lab_15_portfolio.py`, `lab_14_portfolio.py`, `Lab_15_prices.csv` | Reused investment engine, calculation dependency and preserved original price sample. |
| `refresh_prices.py`, `data/price_refresh/` | Refreshed complete-month-period sample, raw Yahoo responses and retrieval metadata. |
| `Lab_19_panel_workbook.md` | Copied corporate screen evidence. |
| `data/corporate_snapshot.json` | Preserved original Lab 19 snapshot. |
| `data/corporate_snapshot_v2.json` | Active reconstructed snapshot using date-bounded tag audit. |
| `screen_reconciliation.py`, `data/nvda_capex_tag_audit.json` | Reproducible Buffett reconstruction and SEC tag evidence. |
| `reserve_sensitivity.py`, `docs/reserve-sensitivity.md` | Reproducible post-hoc reserve and mandate comparisons; not the locked test. |
| `portfolio_stress.py`, `historical_stress.py`, `docs/portfolio-stress.md` | Hypothetical sleeve shocks and a clearly labeled in-sample rolling-window illustration. |
| `review_workflow.py` | Input-bound AI challenge, human disposition and evidence export. |
| `data/locked-changed-input-record.md` | Fill in before the required AI-off run and commit. |
| `tests/test_capstone_engine.py` | Cross-component and reproducibility tests. |
| `docs/` | Required capstone evidence and video-planning files. |
| `docs/course-requirements-and-inventory.md` | Course requirements, remaining work, and source-file inventory. |
| `docs/video-recording-guide.md` | Recording outlines, demonstrations and post-recording checks. |
| `docs/recording-workspace/00-start-here.md` | Numbered recording pages with links to each file in presentation order. |
| `docs/pre-recording-audit.md` | Course-requirement review, verification and remaining instructor questions. |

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

The student supplied a GenAI Studio prompt, displayed model and response;
these and a preliminary challenge are preserved in `docs/validation-and-ai-use.md`.
The record also includes the student's reported time and explanation; the
protective effect of the reserve rule still needs independent validation.

The **AI cross-component challenge** asks for a potential contradiction or
missing assumption grounded in both components. Expand the prompt to see the
data sent, then select **Review the evidence**. The review record requires a
guard-passing challenge, your accept/qualify/reject disposition and your own
independent check; download the record to preserve it. Changing the financial
inputs invalidates the session's prior review. The guard checks response format
and exact quotations, not the truth of the concern. The current-input live
response and Allison's qualified disposition are preserved in
`data/ai-review-evidence-2026-12-04.json` and `docs/validation-and-ai-use.md`.

If the API fails, the course brief permits a manual protocol: copy the exact
displayed prompt into an available permitted AI tool, preserve the tool/model,
date, exact prompt and pasted response, and independently validate its claims
and source quotations. Record the failure, checks and your disposition in the
validation record. The manual result remains unverified until reviewed.

Before submission, resolve the instructor questions in the final checklist,
record and link the videos, replace transcript placeholders with corrected
transcripts, and reconcile the final submission package.
