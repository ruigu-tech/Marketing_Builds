import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pacing import pace  # noqa: E402


class PacingTests(unittest.TestCase):
    def test_on_pace_and_daily_needed(self):
        spend = [{"date": f"2027-01-{d:02d}", "channel": "Meta", "spend": 100} for d in range(1, 11)]
        r = pace({"Meta": 3100}, spend, dt.date(2027, 1, 10))["rows"][0]
        self.assertEqual(r["spent"], 1000)
        self.assertEqual(r["status"], "on pace")
        self.assertAlmostEqual(r["daily_needed"], 100.0)
        self.assertAlmostEqual(r["forecast"], 3100.0)

    def test_over_and_ignores_other_months(self):
        spend = [{"date": "2026-12-31", "channel": "Meta", "spend": 9999}] + \
                [{"date": f"2027-01-{d:02d}", "channel": "Meta", "spend": 150} for d in range(1, 11)]
        r = pace({"Meta": 3100}, spend, dt.date(2027, 1, 10))["rows"][0]
        self.assertEqual(r["status"], "over")
        self.assertEqual(r["spent"], 1500)


if __name__ == "__main__":
    unittest.main()
