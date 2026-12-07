"""Generate a source-anchored, human-reviewable cross-component challenge."""

import json

from ai_explanation import generate_explanation


def evidence_for_review(snapshot, decision, objective, annual_cost, prices_sha256):
    return {
        "corporate": f"Company: {snapshot['company']} ({snapshot['ticker']}); snapshot version: {snapshot.get('version', 'original')}; source: {snapshot.get('source', 'not stated')}; as of: {snapshot['as_of']}; verdicts: {json.dumps(snapshot['verdicts'], sort_keys=True)}; risk: {decision['corporate_risk']}; limitation: {snapshot['limitation']}",
        "portfolio": f"Net objective: {objective}; additional annual cost: {annual_cost}; price file SHA-256: {prices_sha256}; base BIL floor: {decision['base_reserve_floor']}; effective BIL floor: {decision['effective_reserve_floor']}; result: {json.dumps(decision['portfolio_result'], sort_keys=True)}",
        "decision": f"Action: {decision['action_recommendation']} System decision: {decision['system_recommendation']}",
    }


def build_review_prompt(evidence):
    return ("Review the corporate, portfolio and decision evidence for one potential cross-component "
            "contradiction or unsupported assumption. Do not claim that uncertainty is proven. "
            "Do not invent sources or recommend trades. Return ONLY a JSON object with exactly these "
            "keys: concern, corporate_quote, portfolio_quote, verification. The two quote fields "
            "must each be a short, exact substring copied from their named evidence field. "
            "A reserve floor is a minimum, not the selected reserve weight. Do not infer that a "
            "floor changed the selected allocation without a comparable counterfactual. "
            "The verification must describe a practical independent check.\nEvidence:\n" +
            json.dumps(evidence, indent=2))


def validate_review(raw, evidence):
    """Check structure and exact anchors, not financial truth or completeness."""
    try:
        obj = json.loads(raw)
    except (ValueError, TypeError):
        return None, ["Response is not a JSON object."]
    fields = {"concern", "corporate_quote", "portfolio_quote", "verification"}
    if not isinstance(obj, dict) or set(obj) != fields:
        return None, ["Response must contain exactly the four requested fields."]
    if any(not isinstance(obj[k], str) or not obj[k].strip() or len(obj[k]) > 1000 for k in fields):
        return None, ["Each field must be nonempty text of at most 1000 characters."]
    errors = []
    for name in ("corporate", "portfolio"):
        quote = obj[f"{name}_quote"]
        if len(quote.strip()) < 8 or quote not in evidence[name]:
            errors.append(f"The {name} quote is not an exact, substantive source substring.")
    return (None if errors else obj), errors


def generate_review(prompt, evidence, api_key=None):
    raw, _, model = generate_explanation(prompt, api_key=api_key)
    review, issues = validate_review(raw, evidence)
    return raw, review, issues, model
