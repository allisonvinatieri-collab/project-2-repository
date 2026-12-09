"""Streamlit entry point for the integrated capstone decision system."""

from pathlib import Path
import json
import hashlib

import pandas as pd
import streamlit as st
from ai_explanation import build_prompt, generate_explanation
from ai_evidence_review import evidence_for_review, build_review_prompt, generate_review
from portfolio_stress import SCENARIOS, stress_portfolio
from historical_stress import rolling_12_months
from review_workflow import evidence_fingerprint, make_review_record
from forward_sensitivity import run as forward_sensitivity
from ai_scenario import build_scenario_prompt, validate_scenario, generate_scenario, make_scenario_record, LIMITS

from capstone_engine import (
    BASE_RESERVE_FLOOR,
    DEFAULT_OBJECTIVE,
    allocation_search,
    allocation_change_triggers_review,
    baseline_comparison,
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
    st.caption("AI announcement: OpenAI Codex assisted with code, research and documentation; Purdue GenAI Studio generated explanations and an evidence challenge. I own the analysis and decision. Education, not investment advice.")
    st.warning("Decision use deferred: the reserve rule and data require further validation before capital deployment.")

    snapshot = load_corporate_snapshot()
    with st.sidebar:
        st.header("Investment mandate")
        objective = st.number_input("Net historical-return objective", 0.0, 0.20, DEFAULT_OBJECTIVE, 0.005, format="%.3f")
        base_floor = st.number_input("Base BIL reserve floor", 0.0, 1.0, BASE_RESERVE_FLOOR, 0.05, format="%.2f")
        annual_cost = st.number_input("Annual cost assumption", 0.0, 0.05, 0.0, 0.001, format="%.3f")
        st.header("Purdue GenAI Studio")
        api_key = st.text_input("API key", type="password", help="Enter your own Purdue GenAI Studio key to use the AI features. Clear the field when finished.")
        st.caption("Optional for financial calculations. The entered key is used for this browser session and is not included in review downloads. Avoid showing it while recording.")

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
    price_metadata = json.loads((HERE / "data" / "price_refresh" / "metadata.json").read_text(encoding="utf-8"))
    st.caption(f"Price sample: {price_metadata['start_month']} through {price_metadata['end_month']}; retrieved {price_metadata['retrieved_utc']}. Month-end labels identify periods, not verified trading dates.")
    result = decision["portfolio_result"]
    if result is None:
        st.error("No feasible allocation meets the active integrated constraints.")
    else:
        st.dataframe(allocation_table(result).style.format({"Weight": "{:.0%}"}), hide_index=True, width="stretch")
        a, b, c = st.columns(3)
        a.metric("Net historical return", f"{result['net_return']:.2%}")
        b.metric("Annualized volatility", f"{result['volatility']:.2%}")
        c.metric("BIL reserve weight", f"{result['reserve_weight']:.0%}")
        st.caption("The BIL floor is a minimum, not the chosen weight. A selected weight above the floor does not by itself show whether the floor changed the allocation.")
        st.subheader("Illustrative portfolio stress")
        st.caption("Hypothetical sleeve shocks, not predictions or backtests. Weights held constant; no trading costs or rebalancing.")
        stress = stress_portfolio(result["weights"])
        rows = [{"Scenario": name, **{ticker: f"{value:.0%}" for ticker, value in shocks.items()}, "Portfolio impact": f"{stress[name]:.2%}"} for name, shocks in SCENARIOS.items()]
        st.dataframe(pd.DataFrame(rows), hide_index=True, width="stretch")
        hist = rolling_12_months(pd.read_csv(HERE / "data" / "price_refresh" / "monthly_adjusted_prices.csv"), result["weights"])
        st.write(f"In-sample worst rolling 12-month return: **{hist['worst_12_month_return']:.2%}** ({hist['start_period_label']} to {hist['end_period_label']} period labels).")
        st.caption("Weights were chosen using the full sample and then applied retrospectively with monthly rebalancing and no costs; this is not an out-of-sample backtest.")

    with st.expander("Compare the base and effective BIL floors"):
        st.caption("This comparison holds the current price sample, return objective, cost and search grid fixed. It does not validate the reserve rule or establish a hedge.")
        if st.button("Run floor comparison"):
            prices = HERE / "data" / "price_refresh" / "monthly_adjusted_prices.csv"
            base_result = allocation_search(prices, objective, base_floor, annual_cost)
            comparison = []
            for label, floor, outcome in (("Base floor", base_floor, base_result), ("Effective floor", decision["effective_reserve_floor"], result)):
                comparison.append({"Case": label, "Minimum BIL": f"{floor:.0%}", "Selected BIL": f"{outcome['reserve_weight']:.0%}" if outcome else "No feasible mix", "Selected VT": f"{outcome['weights']['VT']:.0%}" if outcome else "No feasible mix", "Net historical return": f"{outcome['net_return']:.2%}" if outcome else "No feasible mix"})
            st.dataframe(pd.DataFrame(comparison), hide_index=True, width="stretch")
            if base_result is not None and result is not None:
                if base_result["weights"] == result["weights"]:
                    st.info("Both floors select the same allocation in this comparison. That does not establish that the floor is valid or would have no effect under other inputs.")
                else:
                    st.info("The selected allocations differ in this comparison. This does not establish that either allocation is suitable or that the rule is a hedge.")
            else:
                st.info("At least one case has no feasible mix on the model's grid under these inputs.")

    st.subheader("Compare portfolio baselines")
    st.caption("Equal weight and inverse volatility are unconstrained references, not recommendations. All rows use the same historical prices, annualization and cost assumption; baselines are not rounded to the search grid.")
    baseline_rows = []
    comparisons = baseline_comparison(HERE / "data" / "price_refresh" / "monthly_adjusted_prices.csv", objective, decision['effective_reserve_floor'], annual_cost)
    for label, item in comparisons.items():
        baseline_rows.append({"Portfolio": label, **{name: f"{item['weights'][name]:.2%}" for name in ('BIL', 'IEF', 'LQD', 'VT')}, "Net historical return": f"{item['net_return']:.2%}", "Volatility": f"{item['volatility']:.2%}", "Return objective": "Pass" if item['meets_objective'] else "Fail", "BIL floor": "Pass" if item['meets_reserve'] else "Fail"})
    if result:
        baseline_rows.append({"Portfolio": "Constrained candidate", **{name: f"{result['weights'][name]:.2%}" for name in ('BIL', 'IEF', 'LQD', 'VT')}, "Net historical return": f"{result['net_return']:.2%}", "Volatility": f"{result['volatility']:.2%}", "Return objective": "Pass", "BIL floor": "Pass"})
    st.dataframe(pd.DataFrame(baseline_rows), hide_index=True, width="stretch")

    st.subheader("Forward-looking mandate check")
    st.caption("A separate 10-year hypothetical case uses PGIM asset-class proxies, not forecasts for these funds. The historical result above is unchanged. This check applies to the fixed default mandate, not the sidebar inputs.")
    if st.button("Run forward-looking check"):
        outlook = forward_sensitivity()
        st.write(f"Historical candidate: {outlook['candidate_proxy_arithmetic_net']:.2%} estimated annual proxy return after hypothetical all-in expenses, versus a 6.00% objective.")
        if outlook["base_30_floor"] is None:
            st.warning("No allocation meets the 6% target with a 30% BIL minimum under these forward-looking proxy assumptions and the five-point grid.")
        else:
            st.write("30% floor case:", outlook["base_30_floor"])
        st.caption("Forecasts are uncertain; asset-class proxies differ from fund returns. Cash uses a geometric proxy. The separate downside test mixes marginal geometric forecast percentiles and is not a portfolio percentile. See docs/forward-mandate.md.")

    st.subheader("Decision-use conditions and reversal triggers")
    st.markdown("- Proposed classroom governance: review at each month-end and within five business days of an identified trigger; these are proposed, not committee-approved, deadlines.\n- Trigger review for missing or stale source evidence, a changed corporate verdict or material holdings exposure, a changed objective or cost, no feasible grid allocation, or a BIL floor breach.\n- A change of at least 20 percentage points in any sleeve across pre-specified comparable windows is a proposed review threshold, not an automatic trading rule.\n- Keep decision use deferred until sources, mandate and reserve-rule rationale are independently supported. A rerun does not authorize deployment.")

    with st.expander("Check a proposed window-change trigger"):
        st.caption("Compare two allocations from pre-specified comparable windows. This checks the proposed threshold only; it does not calculate or approve the allocations.")
        previous_vt = st.number_input("Earlier VT weight (%)", 0.0, 100.0, 35.0, 1.0)
        current_vt = st.number_input("Later VT weight (%)", 0.0, 100.0, 15.0, 1.0)
        if allocation_change_triggers_review({"VT": previous_vt / 100}, {"VT": current_vt / 100}):
            st.warning("VT change meets the proposed 20-percentage-point committee-review threshold.")
        else:
            st.info("VT change is below the proposed 20-percentage-point threshold. Review other sleeves and triggers separately.")

    st.subheader("AI cross-component challenge")
    st.caption("Request a possible contradiction or missing assumption for human review. The guard checks quoted evidence and format, not whether the concern is true. This review cannot approve capital deployment.")
    price_hash = hashlib.sha256((HERE / "data" / "price_refresh" / "monthly_adjusted_prices.csv").read_bytes()).hexdigest()
    evidence = evidence_for_review(snapshot, decision, objective, annual_cost, price_hash)
    review_prompt = build_review_prompt(evidence)
    fingerprint = evidence_fingerprint(evidence)
    if st.session_state.get("review_fingerprint") != fingerprint:
        for key in ("review_raw", "review_model", "review_source", "review_record", "manual_response", "manual_model", "review_reason", "scenario_raw", "scenario_model", "scenario_source", "scenario_record", "scenario_manual_raw", "scenario_manual_model", "scenario_reason", "scenario_chosen", "scenario_disposition"):
            st.session_state.pop(key, None)
        st.session_state["review_fingerprint"] = fingerprint
    with st.expander("View exact challenge prompt and evidence"):
        st.code(review_prompt)
    if st.button("Review the evidence"):
        try:
            with st.spinner("Requesting a challenge from Purdue GenAI Studio..."):
                raw, review, issues, model = generate_review(review_prompt, evidence, api_key=api_key or None)
            st.caption(f"Model: {model}. AI-generated candidate; independent review required.")
            if issues:
                st.error("Review guard failed: " + " ".join(issues))
                with st.expander("Inspect rejected response"):
                    st.text(raw)
            else:
                st.session_state.update(review_raw=raw, review_model=model, review_source="api")
                st.session_state.pop("review_record", None)
        except (ValueError, RuntimeError) as exc:
            st.error(str(exc))

    with st.expander("Manual fallback if the API fails"):
        st.caption("Use the exact prompt above in an available permitted AI tool, paste its exact JSON response, and identify the model. The same guard applies.")
        manual_model = st.text_input("Manual tool and model", key="manual_model")
        manual_raw = st.text_area("Paste exact manual AI response", key="manual_response")
        if st.button("Use manual response"):
            from ai_evidence_review import validate_review
            checked, issues = validate_review(manual_raw, evidence)
            if issues or not manual_model.strip():
                st.error(" ".join(issues) if issues else "Enter the tool and model.")
            else:
                st.session_state.update(review_raw=manual_raw, review_model=manual_model, review_source="manual")
                st.session_state.pop("review_record", None)

    if st.session_state.get("review_raw"):
        from ai_evidence_review import validate_review
        checked, issues = validate_review(st.session_state["review_raw"], evidence)
        if checked:
            st.warning("Format and exact-quote checks passed. The concern and suggested check are unverified.")
            st.write("Potential concern:", checked["concern"])
            st.text("Corporate evidence: " + checked["corporate_quote"])
            st.text("Portfolio evidence: " + checked["portfolio_quote"])
            st.write("Suggested independent check:", checked["verification"])
            with st.form("human_review"):
                disposition = st.selectbox("Your disposition", ["Select", "accept", "qualify", "reject"])
                reasoning = st.text_area("Your independent check and reasoning", key="review_reason")
                submitted = st.form_submit_button("Complete human review")
            if submitted:
                try:
                    record = make_review_record(evidence, review_prompt, st.session_state["review_raw"], st.session_state["review_model"], disposition, reasoning, st.session_state["review_source"])
                    st.session_state["review_record"] = record
                except ValueError as exc:
                    st.error(str(exc))
    if st.session_state.get("review_record"):
        st.success("Human review recorded for the current inputs. The financial system remains deferred.")
        st.download_button("Download review evidence", json.dumps(st.session_state["review_record"], indent=2, ensure_ascii=False), file_name="ai-review-evidence.json", mime="application/json")
    else:
        st.info("Committee review evidence is incomplete until an AI challenge passes its guard and you record your disposition and independent check. The calculation remains visible; decision use remains deferred.")

    st.subheader("AI-proposed scenario for human review")
    st.caption("The AI proposes one change to the historical search. You decide whether to accept, modify, or reject it; only an accepted or modified proposal runs the deterministic engine. This is not an investment order.")
    scenario_inputs = {"objective": objective, "base_reserve_floor": base_floor, "annual_cost": annual_cost}
    scenario_prompt = build_scenario_prompt(evidence)
    with st.expander("View scenario prompt and evidence"):
        st.code(scenario_prompt)
    if st.button("Generate scenario proposal"):
        for key in ("scenario_raw", "scenario_model", "scenario_source", "scenario_record", "scenario_chosen", "scenario_reason", "scenario_disposition"):
            st.session_state.pop(key, None)
        try:
            raw, proposed, issues, model = generate_scenario(scenario_prompt, evidence, scenario_inputs, api_key=api_key or None)
            if issues:
                st.error("Scenario guard failed: " + " ".join(issues))
                st.text(raw)
            else:
                st.session_state.update(scenario_raw=raw, scenario_model=model, scenario_source="api")
                st.session_state.pop("scenario_record", None)
                st.session_state.pop("scenario_chosen", None)
        except (ValueError, RuntimeError) as exc:
            st.error(str(exc))
    with st.expander("Manual scenario fallback"):
        st.caption("Use the exact scenario prompt in a permitted AI tool; paste the exact response and model. The same guard applies.")
        manual_scenario_model = st.text_input("Scenario manual tool and model", key="scenario_manual_model")
        manual_scenario_raw = st.text_area("Paste exact scenario response", key="scenario_manual_raw")
        if st.button("Use manual scenario"):
            for key in ("scenario_raw", "scenario_model", "scenario_source", "scenario_record", "scenario_chosen", "scenario_reason", "scenario_disposition"):
                st.session_state.pop(key, None)
            proposed, issues = validate_scenario(manual_scenario_raw, evidence, scenario_inputs)
            if issues or not manual_scenario_model.strip():
                st.error(" ".join(issues) if issues else "Enter the tool and model.")
            else:
                st.session_state.update(scenario_raw=manual_scenario_raw, scenario_model=manual_scenario_model, scenario_source="manual")
                st.session_state.pop("scenario_record", None)
                st.session_state.pop("scenario_chosen", None)
    if st.session_state.get("scenario_raw"):
        proposed, issues = validate_scenario(st.session_state["scenario_raw"], evidence, scenario_inputs)
        if proposed:
            st.warning("Proposal passed format, range, and quotation checks. Its rationale still requires independent review.")
            st.json(proposed)
            param = proposed["parameter"]
            low, high = LIMITS[param]
            with st.form("scenario_human_review"):
                action = st.selectbox("Scenario disposition", ["Select", "accept", "modify", "reject"], key="scenario_disposition")
                value = st.number_input("Modified value (decimal fraction)", min_value=low, max_value=high, value=float(proposed["proposed_value"]), step=0.005, format="%.4f", key="scenario_chosen")
                reason = st.text_area("Scenario independent check and reasoning", key="scenario_reason")
                submit = st.form_submit_button("Complete scenario review")
            if submit:
                try:
                    st.session_state["scenario_record"] = make_scenario_record(snapshot, evidence, scenario_inputs, scenario_prompt, st.session_state["scenario_raw"], st.session_state["scenario_model"], st.session_state["scenario_source"], action, reason, value)
                except ValueError as exc:
                    st.session_state.pop("scenario_record", None)
                    st.error(str(exc))
    if st.session_state.get("scenario_record"):
        record = st.session_state["scenario_record"]
        if record["after"] is None:
            st.info("Proposal rejected. No alternate scenario was run; the original decision remains deferred.")
        else:
            st.write("Before inputs and decision", {"inputs": record["before_inputs"], **record["before"]})
            st.write("After inputs and decision", {"inputs": record["after_inputs"], **record["after"]})
            st.caption("The historical scenario is hypothetical. The forward-looking mandate check is separate. Neither scenario authorizes deployment.")
        st.download_button("Download scenario evidence", json.dumps(record, indent=2, ensure_ascii=False), file_name="ai-scenario-evidence.json", mime="application/json")

    st.subheader("AI-assisted committee explanation")
    st.caption("Optional: sends the displayed decision inputs to Purdue GenAI Studio. Review the meaning and every claim yourself; the guard cannot establish factual accuracy. No private client data should be sent.")
    prompt = build_prompt(snapshot, decision)
    with st.expander("View exact prompt and data sent"):
        st.code(prompt)
    if st.button("Generate explanation"):
        try:
            with st.spinner("Contacting Purdue GenAI Studio..."):
                explanation, issues, model = generate_explanation(prompt, api_key=api_key or None)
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
