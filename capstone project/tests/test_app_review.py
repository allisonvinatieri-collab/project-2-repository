import json
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest


class AppReviewTests(unittest.TestCase):
    def test_floor_comparison_reports_default_counterfactual(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "capstone_app.py"), default_timeout=30).run()
        next(button for button in app.button if button.label == "Run floor comparison").click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any("Both floors select the same allocation" in item.value for item in app.info))

    def test_manual_review_can_be_saved_and_invalidates_on_input_change(self):
        app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / "capstone_app.py"), default_timeout=30).run()
        self.assertFalse(app.exception)
        raw = json.dumps({"concern": "The link may be unsupported", "corporate_quote": "risk: heightened", "portfolio_quote": "effective BIL floor: 0.3", "verification": "Check the mandate and stress results."})
        app.text_input[0].set_value("Manual test model")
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
