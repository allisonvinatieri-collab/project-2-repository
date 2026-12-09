# When a Company Screen Meets a Portfolio: Building a Decision Tool That Can Say “Defer”

**AI announcement:** OpenAI Codex assisted with code, research and documentation; Purdue GenAI Studio generated explanations and an evidence challenge. I am responsible for reviewing the analysis and owning the decision. **Education, not investment advice.**

*Prepared as the required launch-post draft. Publishing is optional.*

An investment committee rarely makes decisions from one number. A company may look strong through one financial lens and weak through another. A portfolio may meet a historical return target while still resting on assumptions that deserve a challenge. My capstone brings those questions together in a classroom decision-support app—and makes the limits visible when the evidence is not strong enough to act.

The system asks two questions. What action should the committee consider for the portfolio? And should the committee approve the system itself for decision use? For the current example, my recommendation is to keep the candidate allocation for paper review and **defer approving the system for capital deployment**. The app runs, but running is not the same as proving that its rules are appropriate.

## Joining two pieces of earlier work

The corporate component reuses an investor-style screen from my earlier coursework. It applies explicit rules associated with Buffett, Graham and Burry to the same NVIDIA financial information. Those labels describe classroom screening rules; they do not predict what the actual investors would decide.

The investment component reuses a portfolio search across BIL, IEF, LQD and VT. It estimates returns and risk from a fixed historical price sample and searches possible allocations in five-percentage-point increments. The 6% return objective is a hurdle based on those historical estimates, not a promised return.

The connection between the two is deliberately visible. If the corporate panel contains a fail, an experimental rule raises the minimum BIL reserve floor from a default 10% to 30%. The portfolio search then applies that constraint. That rule lets me trace a corporate signal into an investment input. It is also a choice that needs support: a company-specific screen does not automatically tell us how much of a diversified portfolio belongs in Treasury bills.

## A forward-looking challenge

I also constructed a fictional ten-year endowment case with a 4% initial distribution rate, a 2% nominal capital-growth goal and a 10% initial Treasury-bill reserve. Under dated PGIM asset-class proxies and an assumed 0.20% total annual expense, the historical candidate estimates to 4.36% average annual return, and no allocation meets the 6% hurdle with the 30% reserve floor. These are imperfect asset-class proxies, not fund-specific compound-return forecasts. A lower-floor case clears the hurdle narrowly but has high corporate-credit concentration. These findings strengthen my recommendation to defer capital deployment; the full assumptions and checks are in `forward-mandate.md`.

## What the current example shows

The reconstructed NVIDIA snapshot, with an information cutoff of November 30, 2026, reports Buffett pass, Graham pass and Burry fail. One reason for the Burry-rule failure is that NVIDIA's fiscal 2026 operating cash flow was below net income. That is a finding about the screen's specified condition, not proof that the company is in financial distress.

The default portfolio search now produces 65% BIL and 35% VT. Its estimated historical net return is 6.10%, with annualized volatility of 5.28%. The refreshed sample covers complete monthly periods through November 2026, but was retrieved in December and may reflect later vendor adjustments. These are classroom outputs, not a forecast, a guarantee or a recommendation to invest.

The source work also changed how I interpret the corporate screen. The original saved snapshot said Buffett was on watch. An SEC tag audit showed how the earlier selector could miss recent capital-spending values by choosing an older tag first. A separate reconstruction using a per-year fallback produced a pass under the documented rules. I kept the original snapshot and labeled the reconstructed version; because the original run wasn't preserved, I cannot claim to have recovered exactly what happened then.

## A rule can run and still need a challenge

The 30% reserve floor sounds consequential, but in the default example the search selects the same 65% BIL and 35% VT allocation with either a 10% or a 30% minimum. The higher floor is not binding in that case. That finding does not prove it could never affect another portfolio. It does show why I should not claim that this rule changed the default allocation or proved protection.

In a separate historical sensitivity, a hypothetical 9% return objective with a 10% floor produced a 20% BIL / 80% VT candidate, while the 30% floor left no feasible mix on the model's grid. That illustrates a tradeoff: the stricter constraint can make an objective infeasible. It does not make either allocation a recommendation, and it does not validate the floor as a hedge. The assumptions and other scenarios are recorded in `reserve-sensitivity.md`.

Vanguard's September 30, 2026 fact sheet listed NVIDIA as 4.6% of VT. Applying that dated weight to a 35% VT sleeve gives an illustrative 1.61% indirect exposure. Holdings and dates change, so a decision needs a risk budget and broader scenarios.

## Where AI helps—and where I check it

Purdue GenAI Studio can draft an explanation and suggest a contradiction or unsupported assumption. The review workflow requires a guarded AI challenge, a human disposition and an independent-check note before a review record can be downloaded. The guard checks response structure and exact quotations from both evidence fields. The financial decision stays deferred, and changed inputs invalidate the prior session's review.

That guard does not prove the interpretation. In one live response, the AI described the portfolio as assuming a stable 6% return. I rejected that claim: the system uses a historical-return objective, not a guarantee, and the quoted evidence did not support the AI's interpretation. The exact prompt, response and review are preserved in `validation-and-ai-use.md`. The AI challenge contributes to the evidence-review workflow; it cannot approve capital deployment or replace independent financial judgment.

The app rejects missing or unknown verdicts rather than treating incomplete evidence as normal. A classmate ran the updated app, confirmed the floor comparison and tested the AI features; that usability check does not validate the investment rule.

## What comes next

Before asking a committee to rely on the system, I would refresh the data, reconcile price adjustments, define the mandate and test meaningful portfolio-level scenarios.

The project is useful today as a transparent classroom prototype. Its strongest current output is not a confident allocation—it is a clear record of what was calculated, what was challenged and why the decision remains deferred.
