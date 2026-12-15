import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import metrics  # noqa: E402
from build_dashboard import build  # noqa: E402


class MetricsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.kpis = metrics.daily_kpis(metrics.load(ROOT / "sample_data"))

    def test_one_row_per_day(self):
        self.assertEqual(len(self.kpis), 42)
        self.assertEqual(len({r["date"] for r in self.kpis}), 42)

    def test_mer_is_revenue_over_spend(self):
        week = metrics.window(self.kpis, 7)
        self.assertAlmostEqual(week["mer"], round(week["revenue"] / week["spend"], 2))

    def test_checkout_rule_fires(self):
        this_week = metrics.window(self.kpis, 7)
        last_week = metrics.window(self.kpis, 7, 7)
        titles = [a["title"] for a in metrics.next_actions(this_week, last_week)]
        self.assertEqual(titles[0], "Check the checkout")

    def test_no_alerts_when_healthy(self):
        healthy = {"checkout_rate": 0.7, "meta_ctr": 0.02, "cac": 30, "mer": 3, "cvr": 0.03, "email_share": 0.3}
        actions = metrics.next_actions(healthy, healthy)
        self.assertEqual(actions[0]["title"], "No alerts")

    def test_html_builds(self):
        html = build(ROOT / "sample_data", "Test brand", metrics.DEFAULT_TARGETS)
        self.assertIn("Test brand", html)
        self.assertNotIn("__DATA__", html)


if __name__ == "__main__":
    unittest.main()
