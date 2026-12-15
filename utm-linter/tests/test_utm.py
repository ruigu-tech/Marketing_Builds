import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from utm_tool import build, lint, slug  # noqa: E402

RULES = json.loads((ROOT / "rules.json").read_text())


class UtmTests(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(slug(" Spring_Launch 2027! "), "spring-launch-2027")

    def test_build_keeps_other_params(self):
        url = build("https://x.com/p?ref=abc", "facebook", "paid-social", "Spring Launch")
        self.assertIn("ref=abc", url)
        self.assertIn("utm_campaign=spring-launch", url)

    def test_clean_link_passes(self):
        self.assertEqual(lint("https://x.com/?utm_source=google&utm_medium=cpc&utm_campaign=brand", RULES), [])

    def test_problems_found(self):
        probs = lint("https://x.com/?utm_source=klaviyo&utm_medium=paid-social", RULES)
        self.assertTrue(any("missing utm_campaign" in p for p in probs))
        self.assertTrue(any("should use medium" in p for p in probs))


if __name__ == "__main__":
    unittest.main()
