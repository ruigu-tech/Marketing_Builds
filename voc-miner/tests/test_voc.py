import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from voc_mine import mine, sentiment  # noqa: E402

THEMES = json.loads((ROOT / "themes.json").read_text())


class VocTests(unittest.TestCase):
    def test_sentiment(self):
        self.assertEqual(sentiment("Love it, so fresh"), "positive")
        self.assertEqual(sentiment("Stale and bitter"), "negative")
        self.assertEqual(sentiment("Not bitter at all, great"), "positive")
        self.assertEqual(sentiment("whatever", rating="1"), "negative")

    def test_mine_themes_questions_objections(self):
        rows = [{"text": "Delivery was late", "rating": ""}, {"text": "Can I cancel any time?", "rating": ""},
                {"text": "Too expensive for me", "rating": ""}]
        r = mine(rows, THEMES)
        themes = {t["theme"] for t in r["themes"]}
        self.assertIn("delivery", themes)
        self.assertEqual(len(r["questions"]), 1)
        self.assertEqual(len(r["objections"]), 2)


if __name__ == "__main__":
    unittest.main()
