"""Guard an AI scenario proposal and run it only after a human decision."""
import json
import math
from datetime import datetime, timezone

from ai_explanation import generate_explanation
from capstone_engine import integrated_decision
from review_workflow import evidence_fingerprint

LIMITS = {"objective": (0.0, 0.20), "base_reserve_floor": (0.0, 1.0), "annual_cost": (0.0, 0.05)}


def build_scenario_prompt(evidence):
    return ("Propose one specific change to test a potential cross-component assumption. "
            "This is a hypothetical sensitivity test, not investment advice. Return ONLY JSON with exactly "
            "these keys: concern, corporate_quote, portfolio_quote, parameter, proposed_value, rationale. "
            "Quotes must be exact substrings of the corresponding evidence. Parameter must be exactly "
            "objective, base_reserve_floor, or annual_cost. proposed_value must be a JSON number expressed "
            "as a decimal fraction: objective 0 to 0.20, base_reserve_floor 0 to 1, annual_cost 0 to 0.05. "
            "Propose a value different from the current parameter. Do not claim the test proves a hedge.\nEvidence:\n" +
            json.dumps(evidence, indent=2))


def validate_scenario(raw, evidence, inputs):
    try:
        obj = json.loads(raw)
    except (ValueError, TypeError):
        return None, ["Response is not valid JSON."]
    fields = {"concern", "corporate_quote", "portfolio_quote", "parameter", "proposed_value", "rationale"}
    if not isinstance(obj, dict) or set(obj) != fields:
        return None, ["Response must contain exactly the six requested fields."]
    for key in ("concern", "corporate_quote", "portfolio_quote", "rationale"):
        if not isinstance(obj[key], str) or not obj[key].strip() or len(obj[key]) > 1000:
            return None, ["Text fields must contain 1 to 1000 characters."]
    for key in ("corporate", "portfolio"):
        quote = obj[key + "_quote"]
        if len(quote.strip()) < 8 or quote not in evidence[key]:
            return None, [f"The {key} quotation does not match the evidence."]
    param = obj["parameter"]
    if not isinstance(param, str) or param not in LIMITS:
        return None, ["The proposed parameter is not supported."]
    value = obj["proposed_value"]
    if isinstance(value, bool) or not isinstance(value, (float, int)) or not math.isfinite(value):
        return None, ["The proposed value must be a finite JSON number."]
    low, high = LIMITS[param]
    if not low <= value <= high:
        return None, ["The proposed value is outside the allowed range."]
    if math.isclose(value, inputs[param], abs_tol=1e-12, rel_tol=0):
        return None, ["The proposed value must differ from the current input."]
    return obj, []


def generate_scenario(prompt, evidence, inputs, api_key=None):
    raw, _, model = generate_explanation(prompt, api_key=api_key)
    parsed, issues = validate_scenario(raw, evidence, inputs)
    return raw, parsed, issues, model


def make_scenario_record(snapshot, evidence, inputs, prompt, raw, model, source,
                         disposition, reason, chosen_value=None):
    proposal, issues = validate_scenario(raw, evidence, inputs)
    if issues:
        raise ValueError("Invalid proposal: " + " ".join(issues))
    if source not in {"manual", "api"} or not model.strip():
        raise ValueError("Specify the tool/model and access route.")
    if disposition not in {"accept", "modify", "reject"} or not reason.strip():
        raise ValueError("Select a disposition and provide your reasoning.")
    parameter = proposal["parameter"]
    selected = proposal["proposed_value"] if disposition == "accept" else chosen_value
    if disposition != "reject":
        low, high = LIMITS[parameter]
        if isinstance(selected, bool) or not isinstance(selected, (int, float)) or not math.isfinite(selected) or not low <= selected <= high:
            raise ValueError("Chosen value is outside the allowed range.")
        if math.isclose(selected, inputs[parameter], abs_tol=1e-12, rel_tol=0):
            raise ValueError("Chosen value must differ from the current input.")
    before = integrated_decision(snapshot, **inputs)
    after_inputs = {**inputs, parameter: selected} if disposition != "reject" else None
    after = integrated_decision(snapshot, **after_inputs) if after_inputs else None
    return {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "source": source,
            "model_reported": model.strip(), "evidence_sha256": evidence_fingerprint(evidence),
            "evidence": evidence, "prompt": prompt, "raw_response": raw, "proposal": proposal,
            "guard": "structure, range, changed value and exact quotes only; meaning requires human review",
            "disposition": disposition, "human_reason": reason.strip(), "before_inputs": inputs,
            "after_inputs": after_inputs, "before": before, "after": after,
            "limitation": "Hypothetical historical sensitivity only; no authorization for capital deployment."}
