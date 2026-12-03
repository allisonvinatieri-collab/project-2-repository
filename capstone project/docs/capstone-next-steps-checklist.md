# Capstone next-steps checklist

Prepared December 3, 2026 using the [capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md), [Week 15 handout](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-15/student-handout.md), [Week 16 guide](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-16/capstone-submission-week.md), [submission architecture](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/PROJECT-SUBMISSION-ARCHITECTURE.md), [student checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md), and [AI Boundary Card](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/AI-BOUNDARY-CARD.md). This is an actionable synthesis, not a guarantee that every course communication was accessible. Brightspace governs assignment details and deadlines; review it for current instructions and conflicts.

## 1. Confirm current course logistics

- [x] Student reports completing the Brightspace logistics check. Details were not provided here; use the actual assignment's deadline, filenames, manifest and access instructions.
- [ ] For Week 15, bring the working app and weakest evidence to the formative consultation studio. Arrange a classmate or other reviewer for a README-only cold run; the project and submitted work are individual.
- [ ] During the assigned 15-minute [fresh-case return](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/lessons/week-15/changed-input-return.md), use the instructor-supplied input only when given, with AI closed. Independently predict, run, reconcile and decide, and retain the card. Do not obtain the perturbation early. This formative exercise is separate from and cannot replace the locked capstone record.

## 2. Validate the system and its financial case

- [ ] Define the intended user, the finance action, system-use decision, mandate and units. Explain the rationale for linking NVIDIA's screen to the BIL reserve in a diversified portfolio; qualify, revise or remove the link if unsupported.
- [ ] Trace the corporate snapshot to original source facts, filing dates, as-of boundaries and screening calculations; check that the recorded verdicts are accurate and relevant. Refresh or explicitly qualify stale or controlled data.
- [ ] Document the price data source, dates, adjusted/total-return basis, frequency, annualization, currency, versions and assumptions; check for missing or misaligned values and point-in-time issues.
- [ ] The student reports reviewing `docs/evidence-graph-and-failure-budget.md`; complete the remaining source, convention and test gaps and record independent verification.
- [x] Document and test the missing/unknown verdict shared-input failure, its expected contract, decision consequence and repair in `docs/step-2-evidence-and-interface.md`. Student review and additional financial tests remain relevant.
- [ ] Test material assumptions and sensitivity, including whether the reserve rule can change an allocation, and assess any protective-effect claim with appropriate scenarios and data. The observed 10% versus 30% floor case returned the same 70% BIL / 30% VT mix; it is not proof of protection.
- [ ] The student reports reviewing the three failure-budget priorities in `docs/evidence-graph-and-failure-budget.md`; complete their tests and define final monitoring and reversal triggers.

## 3. Complete the required Locked Changed-Input Record

- [ ] Select a material input for a fresh test; close AI. The student independently writes the finance-grounded prediction, exact old/new values and units, expected output direction and decision effect, and timestamp in `data/locked-changed-input-record.md`.
- [ ] Commit that prediction to GitHub before executing the test and record the commit identifier. Do not backfill or alter the prediction afterward.
- [ ] With AI still closed, run the before/after case faithfully, preserve commands, outputs, as-of state and actual decision effect; reconcile the outcome and diagnose unexpected results or explain unchanged action.
- [ ] Include the complete record in `docs/validation-and-ai-use.md`. The earlier Codex comparison and the separate classroom probe do not satisfy this requirement.

## 4. Complete the AI evidence and usability work

- [x] Configure Purdue GenAI Studio, run the explanation and cross-component challenge, preserve prompts, outputs, displayed model, guard outcomes and a challenged claim with the student's disposition in `docs/validation-and-ai-use.md`.
- [ ] Allison confirmed she can explain the calculations, reserve rule, AI guard and deferral; complete any remaining independent verification and named-tool disclosure details before submission.
- [ ] Determine with the instructional team whether the evidence-review call meets the brief's load-bearing requirement. Revise and revalidate if needed. Identify its file/function and validation location in the manifest.
- [x] Test simulated missing-key, timeout, HTTP error, null and malformed-output behavior; document the permitted manual fallback. A live fallback has not been performed; if needed, preserve its exact prompt, output and validation. Avoid private or sensitive data in requests.
- [x] The student reports a successful December 3 classmate README-only cold run on Windows in a clean environment, including testing AI with the classmate's own key; see `docs/validation-and-ai-use.md`. The separate visible-output artifact remains outstanding in Step 5.

## 5. Prepare written evidence and visible output

- [ ] Replace `docs/visible-output.md` placeholder with actual executed output showing material inputs, as-of date, finance result and both decisions without requiring execution. Reproduce and reconcile it. Missing visible executed output triggers the architecture's stated 50% total-score cap.
- [ ] Complete `docs/decision-memo.md`: action and system recommendation first, range, evidence/as-of, assumptions and sensitivities, limitations, risks, failure and monitoring triggers, committee ask and reference to AI-use record. The general checklist gives a two-page memo or eight-main-slide deck limit; confirm applicable Markdown format/length in Brightspace.
- [ ] Complete `docs/validation-and-ai-use.md`, including source boundaries, tests, failures, results, AI disclosure, challenged output, locked record, cold run and failure budget; make it consistent with the final submission.
- [ ] Write `docs/launch-post.md` as an approximately 800-word product story. Draft is required; publishing is optional and not graded.
- [ ] Start README, memo, each video and launch post with the specific AI-use announcement, student ownership of analysis and decision, and “education, not investment advice.” Remove any claim of verification that the student has not performed.

## 6. Record and submit the videos

- [ ] Video 1 (maximum 6:00): explain how the system was built with AI, how the conclusion changed or held, one AI output, the check, and the student's disposition.
- [ ] Video 2 (maximum 10:00): show the submitted repository, architecture, data flow, important code and financial logic; reproduce output, demonstrate the highest-risk validation/changed-input test, and explain a failure mode or limitation.
- [ ] Video 3 (maximum 8:00): open with the system running live, then present the committee decision, range, evidence, assumptions, risk, conditions, reversal triggers and clear ask.
- [ ] Record separately with face on camera unless an approved equivalent applies; use clear audio and enabled captions. Upload as YouTube Unlisted or Public, never Private, or use an approved equivalent if the assignment permits. Keep accessible through the appeal window.
- [ ] Correct substantive transcript errors and save matching `docs/transcript-video-1.txt`, `-2.txt`, and `-3.txt`; attach or link as the assignment directs. Record each video title, stable link, duration and timestamp index in the manifest.

## 7. Final integrity and submission

- [ ] **Reminder:** Before submission, revisit the Locked Changed-Input Record's missing pre-run Git commit. The student reported a 3:16 p.m. pre-run chat timestamp; ask the instructor whether it is acceptable alternative evidence and document the response. Do not backdate or recreate a pre-run commit.
- [ ] **Reminder:** Ask the instructor next week whether the AI cross-component review meets the capstone's load-bearing requirement; record the response and revise if necessary before submission.
- [ ] Complete the actual Brightspace manifest, including all required rows, launch-post link and AI file/function plus validation pointer. The current local 14-row draft is a planning aid; its row labels have not been verified against the actual template. Include repository URL, video links, timestamps, optional deployment and access confirmation.
- [ ] Ensure README, output, memo, validation, videos and transcripts agree on recommendations, assumptions, material numbers and dates; every material number has a source/definition or is labeled an assumption. Give tables/figures textual explanations and avoid color-only meaning.
- [ ] Check repository and video links logged out or with a second account, and give the instructional team access if private. Verify no secrets, `.env`, private data or credentials are committed; `.env.example` names variables without real credentials.
- [ ] Record `GO`, `GO WITH NAMED LIMITATION`, or `NO-GO/CLAIM WITHDRAWN`; resolve missing evidence where possible.
- [ ] Attach the required matching Markdown files and transcripts, submit the manifest and links through Brightspace, then open and retain the submission receipt. Recheck credentials-free access in Week 16.

## Scope and overrides

Edition A and B are personal to keep and compare; neither is submitted for the capstone. There is no Edition A checkpoint for it. Generic PDF and shorter-video instructions elsewhere in the architecture are superseded by its later Markdown and capstone-specific rulings. Hosting and launch-post publication are optional. The Week 15–16 studios are formative, not separate graded assignments; the capstone itself is individual.
