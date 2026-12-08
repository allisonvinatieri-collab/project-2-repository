# 02 — Video 2: technical walkthrough

[Back: Video 1](01-video-1.md) · [Next: Video 3](03-video-3.md)

**Maximum 10:00.** Keep the [Video 2 speaking draft](../video-2-speaking-draft.md) open and follow this order:

1. **Opening and setup:** Show your face, give the required opening, and open the [README run instructions](../../README.md#run-locally). Show how a new user installs dependencies, tests, and starts the app.
2. **Tests:** In the project terminal run `python -m unittest discover -s tests -v`. Show the result and, if useful, the [integration tests](../../tests/test_capstone_engine.py), especially `test_missing_or_unknown_corporate_verdict_blocks_decision`. The test count may change if the project changes; report what the actual run shows.
3. **Architecture:** Open [Streamlit app](../../capstone_app.py), [integration engine](../../capstone_engine.py), and [active corporate snapshot](../../data/corporate_snapshot_v2.json). In the engine, find `corporate_risk_status`, `reserve_floor_from_corporate_risk`, and `integrated_decision`.
4. **Portfolio calculation:** Show [portfolio search and historical estimation](../../Lab_15_portfolio.py), including `lowest_risk_mix` and `estimates_from_prices`. Then return to the running app to show the candidate and baseline table.
5. **Highest-risk comparison:** In the app run **Compare the base and effective BIL floors**. Then open [reserve sensitivity](../reserve-sensitivity.md) to show the separate hypothetical 9% objective.
6. **Locked changed-input record:** Open the [December 7 record](../../data/locked-changed-input-record.md). Explain the prediction, pre-run commit, reported result, and the distinction between its earlier snapshot and the current default. The [December 3 archive](../../data/locked-changed-input-record-2026-12-03-archive.md) is historical evidence.
7. **AI guard and review:** Open [AI challenge and guard](../../ai_evidence_review.py) and [human-review workflow](../../review_workflow.py). Find `generate_review`, `validate_review`, and `make_review_record`; explain what is checked and what still requires judgment.
8. **Stress and limitation:** Open [portfolio stress](../portfolio-stress.md). Explain that hypothetical shocks are assumptions and that the rolling illustration uses weights selected on the same sample.

Use the screen cues in the script rather than trying to show every line of every file. Keep your key off screen and distinguish the locked test from AI-assisted sensitivity checks.
