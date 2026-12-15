import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from kill_hold_scale import decide  # noqa: E402


def ad(spend, purchases, revenue, days=7):
    return {"ad": "x", "spend": spend, "purchases": purchases, "revenue": revenue, "days_live": days}


class DecideTests(unittest.TestCase):
    def test_too_early(self):
        self.assertEqual(decide(ad(20, 0, 0), 30, 2)[0], "TOO EARLY")
        self.assertEqual(decide(ad(200, 0, 0, days=2), 30, 2)[0], "TOO EARLY")

    def test_cut_no_purchase(self):
        self.assertEqual(decide(ad(60, 0, 0), 30, 2)[0], "CUT")

    def test_cut_expensive(self):
        self.assertEqual(decide(ad(300, 5, 300), 30, 2)[0], "CUT")  # CPA 60 = 2x

    def test_scale(self):
        self.assertEqual(decide(ad(250, 10, 600), 30, 2)[0], "SCALE")

    def test_hold(self):
        self.assertEqual(decide(ad(70, 2, 100), 30, 2)[0], "HOLD")


if __name__ == "__main__":
    unittest.main()
