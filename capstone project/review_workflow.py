"""Prepare a human-reviewed evidence challenge tied to exact current inputs."""
import hashlib
import json
from datetime import datetime, timezone

from ai_evidence_review import validate_review


def evidence_fingerprint(evidence):
    encoded = json.dumps(evidence, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def make_review_record(evidence, prompt, raw, model, disposition, reasoning, source):
    review, issues = validate_review(raw, evidence)
    if issues:
        raise ValueError("Cannot complete the review: " + " ".join(issues))
    if disposition not in {"accept", "qualify", "reject"}:
        raise ValueError("Select accept, qualify, or reject.")
    if not reasoning.strip():
        raise ValueError("Provide your independent check and reasoning.")
    if not model.strip() or source not in {"api", "manual"}:
        raise ValueError("Specify the AI model and access route.")
    return {"timestamp_utc": datetime.now(timezone.utc).isoformat(), "source": source,
            "model_reported": model.strip(), "evidence_sha256": evidence_fingerprint(evidence),
            "evidence": evidence, "prompt": prompt, "raw_response": raw, "guard": "format and exact quotes passed; meaning requires independent review",
            "disposition": disposition, "human_check_and_reason": reasoning.strip(), "review": review,
            "system_decision": "defer; a completed AI review is not an authorization"}
