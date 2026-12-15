import csv
import datetime as dt
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from weekly_outcomes import build  # noqa: E402

WEEK = dt.date(2027, 1, 11)


class WeeklyTests(unittest.TestCase):
    def setUp(self):
        self.r = build(list(csv.DictReader((ROOT / "sample_data" / "tasks.csv").open())), WEEK, 14)

    def test_counts(self):
        self.assertEqual(len(self.r["shipped"]), 4)
        self.assertEqual(len(self.r["blocked"]), 2)
        self.assertAlmostEqual(self.r["follow_through"], 0.4)

    def test_carryover_and_escalation(self):
        slipped = {x["task"]: x["carried"] for x in self.r["slipped"]}
        self.assertEqual(slipped["Creator contracts signed"], 2)
        self.assertIn("Creator contracts signed", [x["task"] for x in self.r["escalate"]])


if __name__ == "__main__":
    unittest.main()
