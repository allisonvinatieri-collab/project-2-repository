# Video 1 speaking draft — building the system and checking AI

**Maximum 6:00.** This is a rehearsal script, not a transcript of a recording. Speak in your own words and only make claims you can explain. Stage directions in brackets are not spoken. Check your actual timing and leave a margin for moving between screens.

## Opening and problem

[Show your face and the running app.]

OpenAI Codex assisted with my code, research, and documentation. Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and the decision. This project is for education, not investment advice.

My capstone is a decision-support system for an investment committee. It combines a corporate-finance screen with an investment portfolio search. The committee needs two judgments: what action to take with the portfolio candidate, and whether the system is ready to support an actual investment decision.

My recommendation is to use the allocation for paper review and defer approving the system for actual investment decisions. The system brings the corporate screen and portfolio analysis together, and my testing shows both how the connection affects the model and where its limits are. In particular, the reserve rule is a documented classroom assumption, and the portfolio estimates are based on historical data.

## How I built and changed the system

[Show the app's corporate panel and portfolio result.]

I reused my investor-style corporate-screen work and portfolio-search work from earlier coursework. The corporate component checks NVIDIA against specified classroom rules associated with Buffett, Graham, and Burry. These are coded screening rules; they do not predict what those investors personally would decide.

The investment component estimates returns, volatility, and correlations for BIL, IEF, LQD, and VT from a saved historical price sample. It searches long-only combinations in five-percentage-point increments. The default objective is a six-percent historical-return estimate, not a promise about the future.

The connection is the reserve floor. If any corporate verdict is a fail, the experimental rule raises the default minimum BIL weight from ten percent to thirty percent. The app then runs the allocation search using that minimum. The thirty-percent floor is a design assumption; I have not established that it is a calibrated hedge for NVIDIA risk.

[Show the floor comparison.]

This comparison changed how I explain the result. With the default objective, both a ten-percent floor and a thirty-percent floor select sixty-five percent BIL and thirty-five percent VT. The minimum changed, but the selected allocation did not. The higher floor is not binding in this example. In a separate sensitivity with a hypothetical nine-percent objective, the lower floor produced a feasible candidate and the higher floor did not produce a feasible mix on this grid. The connection can therefore matter under another mandate, but that does not prove it is financially justified.

## AI contribution and a checked error

[Open `data/ai-review-evidence-2026-12-04.json` or the corresponding validation section. Show the concern, quotes, disposition, and reasoning.]

The AI challenge reviews corporate, portfolio, and decision evidence and proposes a possible contradiction or unsupported assumption. The app checks that the response has the requested structure and includes exact quotations from the corporate and portfolio evidence. I must then choose a disposition and enter reasoning before downloading the review record. If inputs change, the app invalidates the prior session review.

In this recorded response, the model raised a valid general concern: the reserve rule is experimental and needs validation. But it also described the rule using the selected sixty-five-percent reserve weight and implied that the rule itself was a source of heightened corporate risk. I qualified the response. The thirty-percent minimum is different from the sixty-five-percent allocation selected by the search, and the corporate verdict determines the risk classification; the reserve rule does not itself create that classification.

The guard passed the response's format and quotations, but that did not establish its interpretation. Codex helped explain this distinction before I recorded my disposition, and that assistance is disclosed in the validation record. I also use the floor comparison to check whether a change in the constraint changes the default result. The comparison supports the narrower finding that the default allocation stays the same; it does not establish protection or validate the floor.

## Closing

My understanding changed from treating a higher reserve as automatically protective to treating the rule as an assumption that needs a portfolio-level rationale and appropriate testing. The current corporate data are reconstructed, historical price results are not forecasts, and the reserve rule is not calibrated. Those limitations are why I recommend further research and paper review while deferring decision use.
