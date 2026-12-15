import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ab_test import analyse, sample_size  # noqa: E402


class AbTests(unittest.TestCase):
    def test_sample_size_reasonable(self):
        n = sample_size(0.10, 0.20)  # 10% to 12%
        self.assertTrue(3500 < n < 4200, n)  # standard tables give about 3,840

    def test_significant_result(self):
        r = analyse(10000, 1000, 10000, 1150)
        self.assertLess(r["p_value"], 0.05)
        self.assertIn("wins", r["verdict"])

    def test_no_difference(self):
        r = analyse(10000, 1000, 10000, 1010)
        self.assertGreater(r["p_value"], 0.05)
        self.assertIn("No clear winner", r["verdict"])

    def test_refuses_early_call(self):
        r = analyse(5000, 500, 5000, 600, planned=10000)
        self.assertIn("Too early", r["verdict"])


if __name__ == "__main__":
    unittest.main()
