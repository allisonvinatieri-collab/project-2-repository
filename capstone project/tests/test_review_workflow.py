import json
import unittest
from review_workflow import evidence_fingerprint, make_review_record


class ReviewWorkflowTests(unittest.TestCase):
    def test_review_requires_anchored_output_and_human_reason(self):
        evidence = {"corporate": "Corporate risk is heightened", "portfolio": "BIL floor is 0.3", "decision": "defer"}
        raw = json.dumps({"concern": "Possible unsupported link", "corporate_quote": "risk is heightened", "portfolio_quote": "BIL floor is 0.3", "verification": "Check the mandate"})
        with self.assertRaises(ValueError):
            make_review_record(evidence, "prompt", raw, "model", "reject", "", "api")
        record = make_review_record(evidence, "prompt", raw, "model", "reject", "The input does not establish causality.", "api")
        self.assertEqual(record["evidence_sha256"], evidence_fingerprint(evidence))
        self.assertIn("defer", record["system_decision"])
        self.assertNotEqual(evidence_fingerprint(evidence), evidence_fingerprint({**evidence, "decision": "changed"}))
