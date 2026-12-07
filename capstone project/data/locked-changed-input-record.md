# Locked Changed-Input Record — December 7, 2026

## Student's prediction, as shared
- **Name:** Allison Vinatieri
- **Student-reported prediction time:** December 7, 2026, 12:00 p.m., America/Indianapolis.
- **Input:** Base BIL reserve floor, `0.10` → `0.20` (10% → 20% of portfolio).
- **Prediction, reproduced as shared:** “I expect a decrease in expected return because my portfolio is allocating more money to a lower return asset. I expect the committee action to stay the same because increasing the BIL to 0.20 would make my portfolio more conservative.”
- **Pre-run prediction commit:** `3bf018d09aefed680bd863bdfd487eb19040e008`, committed December 7, 2026, at 12:06:12 p.m. America/Indianapolis and pushed to GitHub. The student reports running the test afterward at 12:08 p.m.; the exact run seconds were not recorded.
- **AI-off sequence:** The student stated, “I had AI off.” 
- **Execution date/time and command:** The student reports changing the control in the Streamlit app at 12:08 p.m. America/Indianapolis after committing the prediction. The documented launch command is `python -m streamlit run capstone_app.py`.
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
| Action text | Hold any allocation at pilot status and resolve the corporate fail before capital deployment. | Hold any allocation at pilot status and resolve the corporate fail before capital deployment.
### Additional observation reported by the student
At a BIL floor of `0.75` (75%), the student reports that the app displayed: “No feasible allocation meets the active integrated constraints.” The exact other controls, full output, snapshot version and time for this additional observation were not supplied. It is a separate exploratory observation, not part of the original predicted `0.10` → `0.20` test, and does not establish the exact point at which feasibility changes.
## Student's reported reconciliation
- **Student's explanation, as supplied after the test:** “I predicted that nothing would change and I am correct.”
- **Student's subsequent correction:** “the committee action stayed the same but I was wrong that expected return did not decrease.”
- **Student's explanation of the unchanged result:** “Both stayed the same because increasing the BIL reserve by 0.10 is not a significant enough change to affect the optimal portfolio.” This is the student's explanation; the captures show that the effective floor stayed at 30% despite the change in the base floor, and do not by themselves establish a general threshold for when a change is significant.
- **Comparison with preserved prediction:** The original prediction above expected the committee action to stay the same **and expected return to decrease**. The displayed action stayed the same, while displayed return stayed at 6.07%; the explanation's “nothing would change” does not capture the earlier return prediction. The student reported that the return did not decrease, contrary to the original prediction.
- **Actual committee decision effect:** The student states that the committee action stayed the same and supplied the explanation above.
- **Source/assumption/interface checked and any failure diagnosis:** The captures show a 30% effective floor in both runs. The student should consider the distinction between the base and effective floor when explaining the unchanged outcome.
