import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from offer_calc import contribution, economics  # noqa: E402


class OfferTests(unittest.TestCase):
    def test_contribution(self):
        self.assertAlmostEqual(contribution(40, 10, 5, 0.0), 25)
        self.assertAlmostEqual(contribution(40, 10, 5, 0.0, discount=1.0, gifts=5), -20)

    def test_payback_and_ltv(self):
        e = economics(40, 10, 5, 0.0, retention=1.0, cac=50, horizon=3)
        self.assertEqual(e["payback_order"], 2)
        self.assertAlmostEqual(e["ltv"], 75)

    def test_breakeven_retention_is_where_profit_hits_zero(self):
        e = economics(36, 11, 6, 0.03, retention=0.62, cac=33, first_discount=1.0, gifts=9)
        r = e["breakeven_retention"]
        at_r = economics(36, 11, 6, 0.03, retention=r, cac=33, first_discount=1.0, gifts=9)
        self.assertAlmostEqual(at_r["profit_per_customer"], 0, places=1)


if __name__ == "__main__":
    unittest.main()
