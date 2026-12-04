# Capstone recording guide

These are speaking and demonstration prompts, not transcripts. Use your own words, verify every statement, and stop within the capstone time limits. Start each recording on camera with: “OpenAI Codex assisted with code, research and documentation. Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and decision. This is education, not investment advice.”

## Before recording

- Start the current app using the README, verify the displayed snapshot is `v2-reconstructed`, and use the default 6% objective, 10% base BIL floor and zero additional cost. The effective floor should be 30%. If the app says `original` or Buffett `watch`, stop the old server and restart from the updated capstone folder before recording.
- Open the repository, `docs/visible-output.md`, `docs/validation-and-ai-use.md`, `docs/decision-memo.md`, and the source evidence. Make the text readable and test clear audio and the webcam.
- Keep API keys off screen. Generate a challenge for the current inputs, check its evidence and provide your own disposition and independent-check explanation; download the review record. If the API fails, the app offers the documented manual route. A prior live response for the old sample is preserved in the validation record, but is not a completed review of the refreshed inputs.
- Check the active app result against the visible output. Do not claim a live API call or a completed pre-run Git commit that cannot be shown.

## Video 1 — build and AI check, maximum 6:00

Explain the finance problem, how the reused corporate and portfolio components connect, and what changed in your understanding. Show the live AI challenge and its saved prompt and output in `docs/validation-and-ai-use.md`. Explain why you rejected the unsupported assertion of a stable 6% return: the input is a historical-return objective, and exact quotations did not establish the interpretation. State what remains unverified and that the instructor will assess whether the component meets the load-bearing requirement.

## Video 2 — technical walkthrough, maximum 10:00

Open the repository and explain the data flow: `data/corporate_snapshot_v2.json`, `capstone_engine.py`, the experimental floor, the refreshed price file and output. Show `ai_evidence_review.py` and `review_workflow.py`: the prompt/quote guard, human disposition, input fingerprint and guard's limits. Explain the SEC tag fallback reconstruction and show the missing-verdict test by running `python -m unittest discover -s tests -v`. Run `python reserve_sensitivity.py` and explain the default nonbinding floor and hypothetical 9% objective, where a 10% floor is feasible but a 30% floor is not. Show `python portfolio_stress.py` and explain that the shocks are assumptions, not forecasts. Distinguish these AI-assisted tests from the locked record. Explain the clean run and state that the located prediction-file Git commit was after the reported test.

## Video 3 — committee presentation, maximum 8:00

Open with the app running live. Lead with the action: paper review / hold, no capital deployment, and defer approving the system for decision use. Show the default 65% BIL / 35% VT candidate, historical-return estimate 6.10%, volatility 5.28%, and effective floor 30%, then explain the corporate screen and the experimental link. Defend the nonbinding-floor sensitivity, the hypothetical 9% infeasibility and principal risks; state conditions for reconsideration and ask the committee to authorize further research, not deployment. The estimated return is historical, not guaranteed.

## After recording

- Use three separately titled YouTube links, Unlisted or Public and never Private. Record each URL, title, duration and timestamps for the evidence required above.
- Review and correct captions for names, tickers, numbers and financial terms; replace each `docs/transcript-video-*.txt` placeholder with the corresponding actual corrected transcript.
- Complete the Brightspace manifest and test access logged out. Check with the instructor about the AI component and missing pre-run commit before final submission; reconcile the memo, output, validation and videos.
