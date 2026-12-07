import json
import unittest
from pathlib import Path
from unittest.mock import Mock, patch
from streamlit.testing.v1 import AppTest


class AppReviewTests(unittest.TestCase):
    @patch('ai_explanation.requests.post')
    def test_sidebar_key_reaches_both_ai_features_without_export(self, post):
        raw = json.dumps({'concern': 'The rule may need evidence.', 'corporate_quote': 'risk: heightened', 'portfolio_quote': 'effective BIL floor: 0.3', 'verification': 'Compare both floors.'})
        post.side_effect = [Mock(ok=True, json=lambda: {'choices': [{'message': {'content': raw}}]}), Mock(ok=True, json=lambda: {'choices': [{'message': {'content': 'Defer the decision while evidence is checked.'}}]})]
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'capstone_app.py'), default_timeout=30).run()
        next(field for field in app.text_input if field.label == 'API key').set_value('private-test-key')
        next(button for button in app.button if button.label == 'Review the evidence').click().run()
        self.assertFalse(app.exception)
        self.assertEqual(post.call_args.kwargs['headers']['Authorization'], 'Bearer private-test-key')
        app.selectbox[0].select('qualify')
        next(field for field in app.text_area if field.label == 'Your independent check and reasoning').set_value('Compared the floors.')
        next(button for button in app.button if button.label == 'Complete human review').click().run()
        self.assertNotIn('private-test-key', json.dumps(app.session_state['review_record']))
        next(button for button in app.button if button.label == 'Generate explanation').click().run()
        self.assertFalse(app.exception)
        self.assertEqual(post.call_count, 2)
        self.assertEqual(post.call_args.kwargs['headers']['Authorization'], 'Bearer private-test-key')

    def test_floor_comparison_reports_default_counterfactual(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "capstone_app.py"), default_timeout=30).run()
        next(button for button in app.button if button.label == "Run floor comparison").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Both floors select the same allocation" in item.value for item in app.info))

    def test_manual_review_can_be_saved_and_invalidates_on_input_change(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "capstone_app.py"), default_timeout=30).run()
        self.assertFalse(app.exception)
        raw = json.dumps({"concern": "The link may be unsupported", "corporate_quote": "risk: heightened", "portfolio_quote": "effective BIL floor: 0.3", "verification": "Check the mandate and stress results."})
        next(field for field in app.text_input if field.label == "Manual tool and model").set_value("Manual test model")
        app.text_area[0].set_value(raw)
        next(button for button in app.button if button.label == "Use manual response").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(app.selectbox)
        app.selectbox[0].select("qualify")
        app.text_area[1].set_value("The mandate does not establish a hedge; review the sensitivity results.")
        next(button for button in app.button if button.label == "Complete human review").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Human review recorded" in x.value for x in app.success))
        # Both objectives select the same allocation; the review must still reset.
        app.number_input[0].set_value(0.061).run()
        self.assertFalse(app.exception)
        self.assertFalse(any("Human review recorded" in x.value for x in app.success))
        self.assertTrue(any("review evidence is incomplete" in x.value for x in app.info))


if __name__ == "__main__":
    unittest.main()
