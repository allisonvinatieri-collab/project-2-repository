import json
import unittest
from unittest.mock import patch

from ai_evidence_review import validate_review, generate_review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.evidence = {"corporate": "Corporate risk is heightened", "portfolio": "BIL floor is 0.3"}
        self.good = {"concern": "The link may be unsupported", "corporate_quote": "risk is heightened", "portfolio_quote": "BIL floor is 0.3", "verification": "Examine the link and test scenarios."}

    def test_exact_anchors_are_required(self):
        self.assertFalse(validate_review(json.dumps(self.good), self.evidence)[1])
        self.good["portfolio_quote"] = "BIL floor is 0.5"
        self.assertTrue(validate_review(json.dumps(self.good), self.evidence)[1])

    def test_malformed_and_missing_fields_are_rejected(self):
        self.assertTrue(validate_review("not json", self.evidence)[1])
        self.assertTrue(validate_review('{"concern":"missing evidence"}', self.evidence)[1])

    @patch("ai_evidence_review.generate_explanation")
    def test_review_uses_its_own_guard(self, call):
        call.return_value = (json.dumps(self.good), ["numeric guard for explanation"], "test-model")
        _, review, issues, _ = generate_review("prompt", self.evidence)
        self.assertIsNotNone(review)
        self.assertFalse(issues)


if __name__ == "__main__":
    unittest.main()
