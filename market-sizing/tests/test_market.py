import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from market_size import size  # noqa: E402


class MarketTests(unittest.TestCase):
    def test_filter_chain_and_som(self):
        model = {"name": "t", "tam": {"people": 1000000, "annual_spend_per_person": 10},
                 "ltv_tiers": [{"name": "mid", "ltv": 100}],
                 "personas": [{"name": "p", "filters": [{"label": "a", "share": 0.5}, {"label": "b", "share": 0.2}]}],
                 "actual_customers": 500}
        r = size(model)
        self.assertEqual(r["tam_value"], 10000000)
        self.assertAlmostEqual(r["personas"][0]["sam_people"], 100000)
        self.assertAlmostEqual(r["personas"][0]["som_value"][0.01]["mid"], 100000)
        self.assertAlmostEqual(r["check"]["share_of_sam"], 0.005)

    def test_sample_runs(self):
        r = size(json.loads((ROOT / "sample_data" / "coffee_subscription.json").read_text()))
        self.assertEqual(len(r["personas"]), 3)


if __name__ == "__main__":
    unittest.main()
