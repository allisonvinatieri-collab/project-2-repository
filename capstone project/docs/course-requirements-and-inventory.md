# Capstone requirements and file inventory

Reviewed 2026-11-30 against the course [capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md), [submission architecture](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/PROJECT-SUBMISSION-ARCHITECTURE.md), [student checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md), and [Week 15 handout](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-15/student-handout.md). Brightspace governs deadlines, points, submission details, and any conflicts.

## Requirements

- A reproducible Python web app integrating an existing corporate-finance component and an investment component through a material shared input. Disclose reuse and make both a finance action recommendation and an approve/revise/defer/reject recommendation for the system, with conditions, limitations and reversal triggers.
- A load-bearing generative-AI call that does work code cannot, an output guard, and a documented challenged or corrected output. Purdue GenAI Studio is the stated API route; if the API fails, the brief permits a documented manual protocol with exact prompt, pasted output and validation. Identify the file/function and validation evidence in the manifest.
- A Locked Changed-Input Record: the student independently writes an AI-off prediction with exact old/new values, expected direction and decision effect, timestamp and commit before the AI-closed run; then preserves results, decision effect and reconciliation. Do not invent or retrospectively reconstruct this evidence.
- A cross-component test of a contradiction or shared-input failure. Trace material claims to sources, as-of dates, conventions, calculations and tests; consider interface risks, failure budget and a cold-run record.
- An accessible repository with README, dependencies, runnable code, visible executed output showing material inputs, as-of date and result, and content-equivalent evidence. The current `docs/visible-output.md` must be checked for completeness and consistency with an actual run.
- Submit `docs/decision-memo.md`, `docs/validation-and-ai-use.md`, a roughly 800-word `docs/launch-post.md`, three video links and corrected transcripts, and the manifest. Attach the same Markdown files to Brightspace. Editions A and B are personal and are not submitted.
- Video 1: AI-assisted build and tested output, maximum 6 minutes. Video 2: technical overview and validation, maximum 10 minutes. Video 3: committee presentation, opening with the system running live, maximum 8 minutes. YouTube links must be Unlisted or Public, not Private; include face on camera and corrected transcripts. Index the evidence with timestamps in the manifest.
- Open README, memo, each video and launch draft with a specific AI-use announcement, ownership of analysis and decision, and education-not-investment-advice statement. Publishing the launch post is optional.
- Check the 14-row manifest against the actual Brightspace template, confirm repository and video access, reconcile all material numbers, and retain the Brightspace receipt. The course materials state 400 points; confirm the actual assignment header.

## Current status and priorities

API explanation and cross-component challenge features, live output, guard checks and student disposition are documented. The missing-verdict shared-input failure has a repair and test. The December 7 prediction was committed before the student-reported run; the student reports the record is accepted. A visible output, memo and launch-post draft are prepared. The videos are not recorded and transcript placeholders are not transcripts. The corporate snapshot is reconstructed and not current. The reserve floor remains an experimental assumption rather than a validated hedge; price-source and timing limitations remain documented.

## Files gathered

The capstone folder already contained the app, integration engine, snapshot, tests and draft evidence. Copies of the parent repository's `Lab_15_portfolio.py`, `lab_14_portfolio.py`, `Lab_15_prices.csv`, `Lab_19_panel_workbook.md`, and dependency list are now here because the capstone uses or cites them. Originals remain in place so the earlier project continues to work. The capstone engine now reads its local copies. Other parent files, including the robo-advisor and Project 2 submission materials, were retained in their original locations: they are related course work but are not currently imported or required by this implementation. The search covered the parent repository's visible file inventory; it cannot establish that no relevant files exist elsewhere on the computer or in another account.

Copies can diverge from their originals; record and test any future changes. The source workbook is evidence of a prior screen, not a replacement for checking the underlying filings.
