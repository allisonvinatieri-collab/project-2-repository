# Capstone recording guide

For the files arranged in on-screen order, open the [recording workspace](recording-workspace/00-start-here.md).

Detailed rehearsal scripts: [Video 1](video-1-speaking-draft.md), [Video 2](video-2-speaking-draft.md), and [Video 3](video-3-speaking-draft.md). They include screen cues and suggested wording. They are not the corrected transcripts of the recordings; replace each transcript placeholder with the actual spoken words after recording.

## Readiness check — December 7, 2026

The outlines below are speaking aids, not completed transcripts or evidence of independent work. The current app tests passed (25 tests), and a fresh `reserve_sensitivity.py` run reproduced the documented default and 9% cases. Address the following items before final recordings:

- **Locked changed-input record:** The December 7 prediction was committed at 12:06:12 p.m. and pushed before the student-reported run at 12:08 p.m. The student-reported output identifies the original snapshot and prior sample, not the current v2 default. Preserve the earlier December 3 run separately and distinguish the AI-assisted sensitivity below from the locked test.
- **AI component:** Ask whether `ai_evidence_review.py::generate_review` and its guarded human-review workflow meet the load-bearing requirement. The current design generates a challenge and gates a review record; it does not autonomously change the allocation or approve the system. Revise and retest if required.
- **Personal review:** Independently check the corporate source facts, the price-data limitations, the reserve-rule rationale, the AI response and disposition, the memo, and your proposed committee ask. Be ready to explain them in your own words.
- **Cold run:** Allison reports that on December 7 a classmate followed the README, opened the app, confirmed the default results and found no confusing instructions. In a later check of the updated version, all 25 tests passed, the floor comparison displayed the same allocation, the baseline table was visible, and both AI features returned outputs labeled `gpt-oss:120b` after the classmate entered their own API key in the new sidebar field. Individual baseline table values were not supplied; see `docs/validation-and-ai-use.md`.
- **Course logistics:** Check the current Brightspace deadline, submission template, required attachments, and access instructions. The capstone brief and student checklist say Editions A and B are not submitted; the older AI Boundary Card contains conflicting checkpoint language, so ask the instructor if your assignment says otherwise. Week 16 says the manifest has 14 rows; use the actual Brightspace template rather than assuming its row labels.

### Questions to bring to the instructor

1. Does `ai_evidence_review.py::generate_review`, together with the output guard and required human disposition before exporting the review record, satisfy the capstone's load-bearing generative-AI requirement? The live response and validation are in `docs/validation-and-ai-use.md` and `data/ai-review-evidence-2026-12-04.json`.

## Suggested recording sequence and time budget

These are targets, not required timestamps. Speak from your own understanding; record the actual timestamps afterward for the manifest. Leave a margin under each maximum.

| Video | Suggested sequence | Target |
| --- | --- | --- |
| 1 | AI/ownership announcement; finance problem and reused components; how your understanding developed; show one actual AI output, your check and disposition; remaining uncertainty. | 4–5 minutes; maximum 6:00 |
| 2 | Announcement; show repository and startup; trace snapshot → integration rule → portfolio search → output; show AI function and its guard; demonstrate a high-risk validation and its limitation; show how to reproduce. | 7–9 minutes; maximum 10:00 |
| 3 | Open with the app running and announcement; state both decisions; show the current result and assumptions; defend sensitivity, limitations and reversal triggers; end with a concrete committee ask. | 6–7 minutes; maximum 8:00 |

Before recording, verify that app results still match `docs/visible-output.md` and the memo. If the project changes after any recording, reassess whether the recording still represents the submitted version. Never show API keys or private information.

These are speaking and demonstration prompts, not transcripts. Use your own words, verify every statement, and stop within the capstone time limits. Start each recording on camera with: “OpenAI Codex assisted with code, research and documentation. Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and decision. This is education, not investment advice.”

## Before recording

- Start the current app using the README, verify the displayed snapshot is `v2-reconstructed`, and use the default 6% objective, 10% base BIL floor and zero additional cost. The effective floor should be 30%. If the app says `original` or Buffett `watch`, stop the old server and restart from the updated capstone folder before recording.
- Open the repository, `docs/visible-output.md`, `docs/validation-and-ai-use.md`, `docs/decision-memo.md`, and the source evidence. Make the text readable and test clear audio and the webcam.
- Keep API keys off screen. The live current-input challenge and your qualified disposition are saved in `data/ai-review-evidence-2026-12-04.json` and the validation record. You can show that record; if demonstrating a new call, check the new output yourself and download the review evidence. If the API fails, the app offers the documented manual route.
- Check the active app result against the visible output. Do not claim a live API call or a completed pre-run Git commit that cannot be shown.

## Video 1 — build and AI check, maximum 6:00

Explain the finance problem, how the reused corporate and portfolio components connect, and what changed in your understanding. Show the live AI challenge and its saved prompt and output in `docs/validation-and-ai-use.md`. Explain why you rejected the unsupported assertion of a stable 6% return: the input is a historical-return objective, and exact quotations did not establish the interpretation. State what remains unverified and that the instructor will assess whether the component meets the load-bearing requirement.

## Video 2 — technical walkthrough, maximum 10:00

Open the repository and explain the data flow: `data/corporate_snapshot_v2.json`, `capstone_engine.py`, the experimental floor, the refreshed price file and output. Show `ai_evidence_review.py` and `review_workflow.py`: the prompt/quote guard, human disposition, input fingerprint and guard's limits. Explain the SEC tag fallback reconstruction and show the missing-verdict test by running `python -m unittest discover -s tests -v`. In the app, run **Compare the base and effective BIL floors** and show the baseline table; explain the unchanged allocation and why each reference fails a constraint. Use `python reserve_sensitivity.py` to show the hypothetical 9% objective, where a 10% floor is feasible but a 30% floor is not. Show `python portfolio_stress.py` and explain that the shocks are assumptions, not forecasts. Distinguish these AI-assisted tests from the December 7 locked record and its pre-run commit. The earlier December 3 record is archived.

## Video 3 — committee presentation, maximum 8:00

Open with the app running live. Lead with the action: paper review / hold, no capital deployment, and defer approving the system for decision use. Show the default 65% BIL / 35% VT candidate, historical-return estimate 6.10%, volatility 5.28%, and effective floor 30%, then explain the corporate screen and the experimental link. Contrast the two reference portfolios, defend the nonbinding-floor sensitivity and hypothetical 9% infeasibility, and explain that month-end review, five-business-day response and the 20-point window trigger are proposed governance assumptions. State conditions for reconsideration and ask the committee to authorize further research, not deployment. The estimated return is historical, not guaranteed.

## After recording

- Use three separately titled YouTube links, Unlisted or Public and never Private. Record each URL, title, duration and timestamps for the evidence required above.
- Review and correct captions for names, tickers, numbers and financial terms; replace each `docs/transcript-video-*.txt` placeholder with the corresponding actual corrected transcript.
- Complete the Brightspace manifest and test access logged out. Reconcile the memo, output, validation and videos before final submission.
