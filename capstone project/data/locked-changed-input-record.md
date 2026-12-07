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


## Student's prediction, as shared
- **Name:** Allison Vinatieri
- **Student-reported prediction time:** December 7th, 2026, America/Indianapolis.
- **Input:** Base BIL reserve floor, `0.10` → `0.20` (10% → 20% of portfolio).
- **Prediction, reproduced as shared:** “I expect a decrease in expected return because my portfolio is allocating more money to a lower return asset. I expect the committee action to stay the same because increasing the BIL to 0.20 would make my portfolio more conservative.”