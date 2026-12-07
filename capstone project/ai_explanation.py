"""Purdue GenAI Studio explanation, with a conservative output guard."""

import json
import os
import re

import requests

API_URL = "https://genai.rcac.purdue.edu/api/chat/completions"
DEFAULT_MODEL = "gpt-oss:120b"


def build_prompt(snapshot, decision):
    """Expose the exact facts sent to the model for independent review."""
    facts = {"company": snapshot["company"], "as_of": snapshot["as_of"],
             "verdicts": snapshot["verdicts"], "corporate_risk": decision["corporate_risk"],
             "base_reserve_floor": decision["base_reserve_floor"],
             "effective_reserve_floor": decision["effective_reserve_floor"],
             "portfolio_result": decision["portfolio_result"],
             "action": decision["action_recommendation"],
             "system_decision": decision["system_recommendation"],
             "data_limitation": snapshot["limitation"]}
    return ("Write a short committee-facing explanation of the supplied decision, "
            "the connection between corporate risk and the reserve, and an uncertainty. "
            "Use only the facts provided. Do not make new investment recommendations, "
            "invent facts, or include any numbers, numeric words, or dates. "
            "A reserve floor is a minimum, not the selected allocation. Do not claim the floor "
            "changed the allocation without a comparable counterfactual, or that a proposed action "
            "has already been approved. Historical results are not forecasts.\nFacts:\n" + json.dumps(facts, indent=2))


def validate_explanation(text):
    """Reject numeric claims and markup; a human must still check meaning and omissions."""
    if not isinstance(text, str) or not text.strip():
        return ["Empty response."]
    issues = []
    if re.search(r"\d|\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|hundred|thousand|million|billion|percent|percentage)\b", text, re.I):
        issues.append("The response contains a number or numeric word; review it against the source before use.")
    if re.search(r"<[^>]*>|https?://", text, re.I):
        issues.append("The response contains markup or a link.")
    if len(text) > 4000:
        issues.append("The response is too long for the guard.")
    return issues


def generate_explanation(prompt, api_key=None, model=None):
    """Request a non-streaming explanation; never include a key in errors or logs."""
    key = api_key or os.environ.get("GENAI_API_KEY")
    if not key:
        raise ValueError("Enter a Purdue GenAI Studio API key in the sidebar or set GENAI_API_KEY before starting Streamlit.")
    model = model or os.environ.get("GENAI_MODEL", DEFAULT_MODEL)
    try:
        response = requests.post(API_URL, headers={"Authorization": f"Bearer {key}"},
                                 json={"model": model, "messages": [{"role": "user", "content": prompt}], "stream": False}, timeout=120)
    except requests.RequestException as exc:
        raise RuntimeError("Could not reach Purdue GenAI Studio. Check your connection and try again.") from exc
    if not response.ok:
        raise RuntimeError(f"GenAI Studio returned HTTP {response.status_code}; check the key, model, and service status.")
    try:
        data = response.json()
        text = data["choices"][0]["message"]["content"]
        if not isinstance(text, str):
            raise TypeError
    except (ValueError, TypeError, KeyError, IndexError):
        raise RuntimeError("GenAI Studio returned an empty or unexpected response; retry later.") from None
    return text, validate_explanation(text), model
