import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cohort_ltv import analyse  # noqa: E402


class CohortTests(unittest.TestCase):
    def test_retention_ltv_and_repeat(self):
        rows = [
            {"order_id": 1, "customer_id": "a", "created_at": "2027-01-05", "total": 50},
            {"order_id": 2, "customer_id": "a", "created_at": "2027-02-04", "total": 50},
            {"order_id": 3, "customer_id": "b", "created_at": "2027-01-20", "total": 30},
            {"order_id": 4, "customer_id": "c", "created_at": "2027-02-10", "total": 40},
        ]
        r = analyse(rows, months=2)
        jan = r["cohorts"][0]
        self.assertEqual(jan["customers"], 2)
        self.assertEqual(jan["retention"][:2], [1.0, 0.5])
        self.assertEqual(jan["ltv"][:2], [40.0, 65.0])
        self.assertIsNone(jan["ltv"][2])  # cohort not old enough
        self.assertAlmostEqual(r["repeat_rate"], 1 / 3)
        self.assertEqual(r["median_days_to_2nd"], 30)


if __name__ == "__main__":
    unittest.main()
