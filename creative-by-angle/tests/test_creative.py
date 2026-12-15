import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from creative_analysis import analyse, parse  # noqa: E402

FIELDS = ["format", "angle", "creator", "version"]


class CreativeTests(unittest.TestCase):
    def test_parse(self):
        self.assertEqual(parse("VID_hook-a_Nate_v1", FIELDS)["angle"], "hook-a")
        self.assertIsNone(parse("bad name", FIELDS))

    def test_aggregate_and_rank(self):
        rows = [
            {"ad_name": "VID_a_x_v1", "spend": 100, "impressions": 1000, "clicks": 10, "purchases": 4, "revenue": 300},
            {"ad_name": "VID_a_y_v2", "spend": 100, "impressions": 1000, "clicks": 10, "purchases": 2, "revenue": 100},
            {"ad_name": "IMG_b_x_v1", "spend": 100, "impressions": 1000, "clicks": 10, "purchases": 1, "revenue": 50},
            {"ad_name": "oops", "spend": 5, "impressions": 1, "clicks": 0, "purchases": 0, "revenue": 0},
        ]
        tables, unparsed = analyse(rows, FIELDS)
        self.assertEqual(tables["angle"][0]["value"], "a")
        self.assertAlmostEqual(tables["angle"][0]["roas"], 2.0)
        self.assertEqual(unparsed, ["oops"])


if __name__ == "__main__":
    unittest.main()
