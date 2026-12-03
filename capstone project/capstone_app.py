"""Streamlit entry point for the integrated capstone decision system."""

from pathlib import Path

import pandas as pd
import streamlit as st
from ai_explanation import build_prompt, generate_explanation
from ai_evidence_review import evidence_for_review, build_review_prompt, generate_review

from capstone_engine import (
    BASE_RESERVE_FLOOR,
    DEFAULT_OBJECTIVE,
    integrated_decision,
    load_corporate_snapshot,
)


HERE = Path(__file__).resolve().parent


def allocation_table(result: dict | None) -> pd.DataFrame:
    if result is None:
        return pd.DataFrame()
    return pd.DataFrame({"Sleeve": result["weights"].keys(), "Weight": result["weights"].values()})


def main() -> None:
    st.set_page_config(page_title="Capstone Integrated Financial Analysis", layout="wide")
    st.title("Capstone — Integrated Financial Analysis System")
    st.caption("AI announcement: Generative AI assisted with code and documentation. I verified the reported calculations and own the analysis and decision. Education, not investment advice.")
    st.warning("Starter status: this system is not yet approved for decision use. Complete the AI component, changed-input record, source refresh, and evidence files before submission.")

    snapshot = load_corporate_snapshot()
    with st.sidebar:
        st.header("Investment mandate")
        objective = st.number_input("Net historical-return objective", 0.0, 0.20, DEFAULT_OBJECTIVE, 0.005, format="%.3f")
        base_floor = st.number_input("Base BIL reserve floor", 0.0, 1.0, BASE_RESERVE_FLOOR, 0.05, format="%.2f")
        annual_cost = st.number_input("Annual cost assumption", 0.0, 0.05, 0.0, 0.001, format="%.3f")

    try:
        decision = integrated_decision(snapshot, objective=objective, base_reserve_floor=base_floor, annual_cost=annual_cost)
    except (KeyError, TypeError, ValueError) as exc:
        st.error(f"Decision unavailable: {exc}")
        st.stop()
    st.subheader("Two-part committee recommendation")
    left, right = st.columns(2)
    left.metric("Portfolio action", "Review / hold" if decision["portfolio_result"] else "No allocation")
    right.metric("System decision", decision["system_recommendation"].upper())
    st.write(decision["action_recommendation"])

    st.subheader("Cross-component integration")
    st.caption(f"Snapshot: {snapshot.get('version', 'original')}; information cutoff: {snapshot['as_of']}.")
    st.write(f"Corporate input: **{snapshot['ticker']}** has Buffett {snapshot['verdicts']['Buffett']}, Graham {snapshot['verdicts']['Graham']}, and Burry {snapshot['verdicts']['Burry']}. This is **{decision['corporate_risk']}** corporate risk.")
    st.write(f"The experimental rule sets the BIL floor from a base of **{decision['base_reserve_floor']:.0%}** to **{decision['effective_reserve_floor']:.0%}** before the allocation search. This rule is not a validated hedge.")
    st.caption(snapshot["limitation"])

    st.subheader("Integrated allocation result")
    result = decision["portfolio_result"]
    if result is None:
        st.error("No feasible allocation meets the active integrated constraints.")
    else:
        st.dataframe(allocation_table(result).style.format({"Weight": "{:.0%}"}), hide_index=True, width="stretch")
        a, b, c = st.columns(3)
        a.metric("Net historical return", f"{result['net_return']:.2%}")
        b.metric("Annualized volatility", f"{result['volatility']:.2%}")
        c.metric("BIL reserve weight", f"{result['reserve_weight']:.0%}")

    st.subheader("Decision-use conditions and reversal triggers")
    st.markdown("- Refresh and verify the corporate source as of the decision date.\n- Complete the guarded generative-AI component and a documented challenged output.\n- Complete and commit the Locked Changed-Input Record before its AI-off execution.\n- Defer/revise if the corporate fail remains, an approved stress is infeasible, or the integration changes the recommendation without an approved rule.")

    st.subheader("AI cross-component challenge")
    st.caption("Request a possible contradiction or missing assumption for human review. The guard checks quoted evidence and format, not whether the concern is true. This review cannot approve capital deployment.")
    evidence = evidence_for_review(snapshot, decision)
    review_prompt = build_review_prompt(evidence)
    with st.expander("View exact challenge prompt and evidence"):
        st.code(review_prompt)
    if st.button("Review the evidence"):
        try:
            with st.spinner("Requesting a challenge from Purdue GenAI Studio..."):
                raw, review, issues, model = generate_review(review_prompt, evidence)
            st.caption(f"Model: {model}. AI-generated candidate; independent review required.")
            if issues:
                st.error("Review guard failed: " + " ".join(issues))
                with st.expander("Inspect rejected response"):
                    st.text(raw)
            else:
                st.warning("Format and source-quote checks passed; the concern and suggested check are unverified.")
                st.write("Potential concern:", review["concern"])
                st.text("Corporate evidence: " + review["corporate_quote"])
                st.text("Portfolio evidence: " + review["portfolio_quote"])
                st.write("Suggested independent check:", review["verification"])
                st.text_area("Exact response for your validation record", raw, height=180)
        except (ValueError, RuntimeError) as exc:
            st.error(str(exc))

    st.subheader("AI-assisted committee explanation")
    st.caption("Optional: sends the displayed decision inputs to Purdue GenAI Studio. Review the meaning and every claim yourself; the guard cannot establish factual accuracy. No private client data should be sent.")
    prompt = build_prompt(snapshot, decision)
    with st.expander("View exact prompt and data sent"):
        st.code(prompt)
    if st.button("Generate explanation"):
        try:
            with st.spinner("Contacting Purdue GenAI Studio..."):
                explanation, issues, model = generate_explanation(prompt)
            st.caption(f"Model: {model}. Generated draft; not an independent validation.")
            if issues:
                st.error("Guard failed: " + " ".join(issues))
                with st.expander("Inspect rejected output for validation"):
                    st.text(explanation)
            else:
                st.warning("Guard passed its limited checks. Independently verify every claim before use.")
                st.text(explanation)
        except (ValueError, RuntimeError) as exc:
            st.error(str(exc))


if __name__ == "__main__":
    main()
