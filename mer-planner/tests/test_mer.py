import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from mer_plan import plan  # noqa: E402


class MerTests(unittest.TestCase):
    def test_targets(self):
        p = plan(100000, 0.6, 30000, 10000, 50, 0.5)
        self.assertAlmostEqual(p["max_spend"], 20000)
        self.assertAlmostEqual(p["required_mer"], 5.0)
        self.assertAlmostEqual(p["breakeven_mer"], 100000 / 30000)
        self.assertAlmostEqual(p["max_cac"], 20000 / 1000)

    def test_impossible_target(self):
        self.assertFalse(plan(50000, 0.5, 30000, 5000, 50, 0.5)["ok"])


if __name__ == "__main__":
    unittest.main()
