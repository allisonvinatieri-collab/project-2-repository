# Pre-recording audit — December 4, 2026

Scope: [capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md), [submission architecture](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/PROJECT-SUBMISSION-ARCHITECTURE.md), local app and evidence. Brightspace's assignment details and rubric were not independently accessed. An A grade cannot be guaranteed.

| Course requirement | Evidence / status |
| --- | --- |
| Runnable Python web app and reuse | Streamlit app, README, dependencies and corporate/portfolio files. Classmate cold run reported successful on Windows, including AI with their own key. |
| Material integration | Corporate fail changes the BIL floor; default case has a 30% effective floor. The floor is nonbinding in the default result but makes a hypothetical 9% objective infeasible on this model's grid; see `reserve-sensitivity.md`. It is an experimental assumption, not a validated hedge. |
| Load-bearing generative AI, guard and challenge | `ai_evidence_review.py::generate_review` and `review_workflow.py`: a guarded AI challenge plus human disposition and check are required for the review-evidence record; raw calculations remain visible and decision use deferred. The current-input Purdue response and Allison's qualified disposition are preserved in `data/ai-review-evidence-2026-12-04.json`; Codex explained the distinction before her review. Instructor determination of load-bearing status remains needed. |
| Locked Changed-Input Record | Student's prediction, reported results and explanation are preserved. The only located commit was at 3:50 p.m., after the reported 3:20 p.m. test; the course calls for a pre-run commit. Instructor review of the reported 3:16 p.m. chat evidence remains needed. No retroactive commit is claimed. |
| Cross-component test | Missing or unknown verdict test blocks decision; expected interface and repair are recorded in `step-2-evidence-and-interface.md`. |
| Two-part decision / evidence | Memo and visible output recommend review/hold and defer system decision use; both show default 65% BIL / 35% VT, 6.10% historical net return and 5.28% volatility. Sources, assumptions and trigger conditions are stated. The rule and financial range are not validated for deployment. |
| Recorded submission | Not yet recorded. Video 1 ≤6:00; Video 2 ≤10:00; Video 3 ≤8:00 and opens with the system running. Face-on-camera, three eligible links and corrected actual transcripts required. |
| Written package | Memo, validation record, visible output and launch-post draft exist; student must review them. GitHub links and 14 actual Brightspace manifest rows need final checking. |

## Verification

Before the December 4 refresh, the then-current 16-test suite passed and Streamlit AppTest loaded `v2-reconstructed` without app exceptions. Simulated tests are not a live API or grader access check. The prior price file's original raw download and exact retrieval time are unavailable, and the original corporate run was not preserved. The refreshed data have separately preserved raw responses and metadata.

The original-data sensitivity was subsequently replaced by a refreshed complete-month-period sample and expanded tests; the original data and results remain archived. The 22-test suite passed after the refresh, including provider-response reconciliation, shock arithmetic, rolling-return compounding and an interactive manual-review workflow test. The additional tests do not establish that the reserve is a validated hedge. The current-input live review and student's disposition are preserved, with the assistance noted; the instructor must determine whether the design meets the load-bearing requirement.

## Before recording

Read the memo and launch post and make sure they reflect your own analysis. Rehearse the tests and claims in `video-recording-guide.md`. If possible, ask the instructor about both unresolved requirements before final recordings so that any required repair can be demonstrated. Do not claim either issue is resolved until a ruling or valid evidence exists.
