import datetime as dt
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from onboarding_kit import build, workday  # noqa: E402


class OnboardingTests(unittest.TestCase):
    def test_workday_skips_weekend(self):
        self.assertEqual(workday(dt.date(2027, 1, 15), 1), dt.date(2027, 1, 18))  # Fri -> Mon

    def test_access_respects_roles(self):
        cfg = json.loads((ROOT / "sample_data" / "client.json").read_text())
        access, plan = build(cfg)
        self.assertEqual(len(access), 17)
        klaviyo = {a["person"] for a in access if a["platform"] == "Klaviyo"}
        self.assertEqual(klaviyo, {"Alex", "Sam"})
        self.assertEqual(plan[0]["date"], dt.date(2027, 2, 1))
        self.assertEqual(plan[-1]["date"], dt.date(2027, 2, 5))


if __name__ == "__main__":
    unittest.main()
