import datetime as dt
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from ad_tracker import compare, load  # noqa: E402


class TrackerTests(unittest.TestCase):
    def test_sample_changes(self):
        c = compare(load(ROOT / "sample_data" / "week_01.csv"), load(ROOT / "sample_data" / "week_02.csv"), dt.date(2027, 1, 14))
        self.assertEqual(len(c["added"]), 3)
        self.assertEqual(len(c["stopped"]), 2)
        self.assertEqual(c["longest"][0]["ad_id"], "a1")
        self.assertEqual(c["hook_words"][0][0], "cafe")


if __name__ == "__main__":
    unittest.main()
