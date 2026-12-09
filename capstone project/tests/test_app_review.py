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

    def test_forward_check_reports_infeasibility(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "capstone_app.py"), default_timeout=30).run()
        next(button for button in app.button if button.label == "Run forward-looking check").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any("No allocation meets the 6% target" in item.value for item in app.warning))

    def test_manual_scenario_requires_review_and_invalidates_on_change(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "capstone_app.py"), default_timeout=30).run()
        raw = json.dumps({"concern": "The hurdle may change feasibility.", "corporate_quote": "risk: heightened", "portfolio_quote": "effective BIL floor: 0.3", "parameter": "objective", "proposed_value": .09, "rationale": "Compare a higher hurdle."})
        next(x for x in app.text_input if x.label == "Scenario manual tool and model").set_value("Manual test model")
        next(x for x in app.text_area if x.label == "Paste exact scenario response").set_value(raw)
        next(x for x in app.button if x.label == "Use manual scenario").click().run()
        self.assertFalse(app.exception)
        with self.assertRaises(KeyError):
            app.session_state["scenario_record"]

        next(x for x in app.selectbox if x.label == "Scenario disposition").select("accept")
        next(x for x in app.text_area if x.label == "Scenario independent check and reasoning").set_value("Compared the objective with the mandate.")
        next(x for x in app.button if x.label == "Complete scenario review").click().run()
        self.assertFalse(app.exception)
        self.assertIsNone(app.session_state["scenario_record"]["after"]["portfolio_result"])
        next(x for x in app.number_input if x.label == "Net historical-return objective").set_value(.061).run()
        self.assertFalse(app.exception)
        with self.assertRaises(KeyError):
            app.session_state["scenario_record"]

    @patch('ai_explanation.requests.post')
    def test_scenario_api_uses_key_and_does_not_export_it(self, post):
        raw = json.dumps({"concern": "The hurdle may change feasibility.", "corporate_quote": "risk: heightened", "portfolio_quote": "effective BIL floor: 0.3", "parameter": "objective", "proposed_value": .09, "rationale": "Compare a higher hurdle."})
        post.return_value = Mock(ok=True, json=lambda: {'choices': [{'message': {'content': raw}}]})
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'capstone_app.py'), default_timeout=30).run()
        next(x for x in app.text_input if x.label == 'API key').set_value('private-scenario-key')
        next(x for x in app.button if x.label == 'Generate scenario proposal').click().run()
        self.assertFalse(app.exception)
        self.assertEqual(post.call_args.kwargs['headers']['Authorization'], 'Bearer private-scenario-key')
        next(x for x in app.selectbox if x.label == 'Scenario disposition').select('reject')
        next(x for x in app.text_area if x.label == 'Scenario independent check and reasoning').set_value('The proposed hurdle is not justified.')
        next(x for x in app.button if x.label == 'Complete scenario review').click().run()
        self.assertFalse(app.exception)
        self.assertIsNone(app.session_state['scenario_record']['after'])
        self.assertNotIn('private-scenario-key', json.dumps(app.session_state['scenario_record']))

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
        next(field for field in app.number_input if field.label == "Net historical-return objective").set_value(0.061).run()
        self.assertFalse(app.exception)
        self.assertFalse(any("Human review recorded" in x.value for x in app.success))
        self.assertTrue(any("review evidence is incomplete" in x.value for x in app.info))


if __name__ == "__main__":
    unittest.main()
