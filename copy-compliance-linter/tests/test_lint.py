import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from compliance_lint import lint, load_rules  # noqa: E402

RULES = load_rules(ROOT / "rules.json")


class LintTests(unittest.TestCase):
    def test_flags_health_and_attributes(self):
        hits = lint("This tea cures headaches.\nAre you overweight?", RULES)
        cats = {h["category"] for h in hits}
        self.assertIn("health claim", cats)
        self.assertIn("personal attributes", cats)
        self.assertEqual(hits[0]["severity"], "high")

    def test_clean_copy_passes(self):
        self.assertEqual(lint("Roasted within 48 hours of shipping. Rated 4.8 by 2,000 customers.", RULES), [])


if __name__ == "__main__":
    unittest.main()
