import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from churn_monitor import analyse  # noqa: E402


def sub(created, cancelled="", orders=1):
    return {"subscription_id": "x", "created_at": created, "cancelled_at": cancelled, "orders_paid": orders}


class ChurnTests(unittest.TestCase):
    def test_same_day_cancel_alarm(self):
        rows = [sub("2027-01-04T10:00") for _ in range(9)] + [sub("2027-01-04T10:00", "2027-01-04T15:00", 0)]
        rows += [sub("2027-01-25T10:00") for _ in range(6)] + [sub("2027-01-25T10:00", "2027-01-25T12:00", 0) for _ in range(4)]
        r = analyse(rows, 3, 0.0)
        self.assertAlmostEqual(r["weeks"][0]["sdc_rate"], 0.1)
        self.assertAlmostEqual(r["weeks"][-1]["sdc_rate"], 0.4)
        self.assertTrue(any("Same-day" in a for a in r["alarms"]))

    def test_breakeven_alarm_uses_mature_cohorts_only(self):
        rows = [sub("2026-10-05T10:00", orders=1) for _ in range(8)] + [sub("2026-10-05T10:00", orders=3) for _ in range(2)]
        rows += [sub("2027-01-25T10:00", orders=1) for _ in range(10)]
        r = analyse(rows, 3, 0.35)
        self.assertAlmostEqual(r["mature_breakeven_share"], 0.2)
        self.assertTrue(any("break-even" in a or "paid orders" in a for a in r["alarms"]))


if __name__ == "__main__":
    unittest.main()
