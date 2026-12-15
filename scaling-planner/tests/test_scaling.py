import datetime as dt
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scaling_plan import choose_method, plan, schedule  # noqa: E402


class ScalingTests(unittest.TestCase):
    def test_schedule_ends_on_target_and_steps_by_20pct(self):
        rows = schedule(100, 200, 0.2, 3, dt.date(2027, 2, 1))
        self.assertEqual(rows[0]["budget"], 100)
        self.assertEqual(rows[1]["budget"], 120)
        self.assertEqual(rows[-1]["budget"], 200)
        self.assertEqual((rows[1]["date"] - rows[0]["date"]).days, 3)

    def test_not_ready_when_cpa_above_target(self):
        self.assertFalse(plan(100, 500, 40, 30, 1.5)["ready"])

    def test_method(self):
        self.assertEqual(choose_method(100, 200, 2.8)[0], "horizontal")
        self.assertEqual(choose_method(100, 600, 1.5)[0], "both")
        self.assertEqual(choose_method(100, 300, 1.5)[0], "vertical")


if __name__ == "__main__":
    unittest.main()
