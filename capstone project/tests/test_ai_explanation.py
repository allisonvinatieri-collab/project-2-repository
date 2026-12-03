import unittest
from unittest.mock import Mock, patch
import requests

from ai_explanation import generate_explanation, validate_explanation


class AIExplanationTests(unittest.TestCase):
    def test_guard_rejects_numeric_claim(self):
        self.assertTrue(validate_explanation("The reserve is 30%."))
        self.assertTrue(validate_explanation("The reserve is thirty percent."))
        self.assertFalse(validate_explanation("Defer while the corporate risk is reviewed."))

    @patch("ai_explanation.requests.post")
    def test_request_and_guard(self, post):
        post.return_value = Mock(ok=True, json=lambda: {"choices": [{"message": {"content": "Reserve is 50%."}}]})
        text, issues, model = generate_explanation("test prompt", api_key="test-key", model="test-model")
        self.assertEqual(model, "test-model")
        self.assertTrue(issues)
        self.assertEqual(post.call_args.kwargs["json"]["messages"][0]["content"], "test prompt")

    @patch("ai_explanation.requests.post")
    def test_null_response_is_handled(self, post):
        post.return_value = Mock(ok=True, json=lambda: None)
        with self.assertRaises(RuntimeError):
            generate_explanation("test", api_key="test-key")

    @patch.dict("os.environ", {}, clear=True)
    @patch("ai_explanation.requests.post")
    def test_missing_key_does_not_send_request(self, post):
        with self.assertRaisesRegex(ValueError, "GENAI_API_KEY"):
            generate_explanation("test")
        post.assert_not_called()

    @patch("ai_explanation.requests.post", side_effect=requests.Timeout("timeout"))
    def test_network_timeout_gives_safe_error(self, post):
        with self.assertRaisesRegex(RuntimeError, "Could not reach"):
            generate_explanation("test", api_key="test-key")

    @patch("ai_explanation.requests.post")
    def test_http_error_does_not_expose_response_or_key(self, post):
        post.return_value = Mock(ok=False, status_code=401, text="test-key")
        with self.assertRaises(RuntimeError) as caught:
            generate_explanation("test", api_key="test-key")
        self.assertIn("401", str(caught.exception))
        self.assertNotIn("test-key", str(caught.exception))


if __name__ == "__main__":
    unittest.main()
