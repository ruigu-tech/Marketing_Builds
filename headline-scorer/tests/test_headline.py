import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from headline_score import score  # noqa: E402


class HeadlineTests(unittest.TestCase):
    def test_specific_reader_first_beats_hype(self):
        good = score("Your morning coffee for under $1 a cup")
        bad = score("Northwind: a revolutionary premium coffee experience", brand="Northwind")
        self.assertGreater(good["score"], bad["score"] + 30)

    def test_hype_fix_suggested(self):
        r = score("Discover the ultimate journey of flavour")
        self.assertIn("hype", r["fix"].lower())

    def test_score_range(self):
        r = score("Coffee")
        self.assertTrue(0 <= r["score"] <= 100)


if __name__ == "__main__":
    unittest.main()
