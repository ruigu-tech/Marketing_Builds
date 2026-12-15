import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from case_study import card, report  # noqa: E402


class CaseTests(unittest.TestCase):
    def setUp(self):
        self.c = card(json.loads((ROOT / "sample_data" / "engagement.json").read_text()))

    def test_metric_direction(self):
        m = {x["name"]: x for x in self.c["metrics"]}
        self.assertTrue(m["New-customer CAC"]["improved"])
        self.assertFalse(m["Same-day cancellation rate"]["improved"])

    def test_team_and_delivery(self):
        self.assertAlmostEqual(self.c["composite"], 4.0)
        self.assertEqual(self.c["weakest"], "dependability")
        self.assertAlmostEqual(self.c["shipped"], 17 / 24)
        self.assertIn("benchmark card", report(self.c))


if __name__ == "__main__":
    unittest.main()
