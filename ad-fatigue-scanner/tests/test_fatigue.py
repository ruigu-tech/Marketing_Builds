import datetime as dt
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import fatigue_scan as fs  # noqa: E402


def rows(ad, ctr_recent, ctr_prior, video=False):
    out = []
    for i in range(14):
        d = dt.date(2027, 1, 18) + dt.timedelta(days=i)
        ctr = ctr_recent if i >= 7 else ctr_prior
        cpc = 1.5 if i >= 7 else 1.0
        clicks = 10000 * ctr
        out.append({"date": d.isoformat(), "ad": ad, "impressions": 10000, "reach": 6000, "clicks": clicks,
                    "spend": clicks * cpc, "video_3s_views": 3000 if video else ""})
    return out


class FatigueTests(unittest.TestCase):
    def test_flags_ad_with_two_signals(self):
        res = fs.scan(rows("tired", 0.008, 0.012), dt.date(2027, 1, 31))
        self.assertTrue(res[0]["flagged"])
        self.assertEqual(len(res[0]["signals"]), 2)  # CTR and CPC

    def test_stable_ad_not_flagged(self):
        r = rows("fine", 0.012, 0.012)
        for x in r:
            x["spend"] = x["clicks"]  # flat CPC
        res = fs.scan(r, dt.date(2027, 1, 31))
        self.assertFalse(res[0]["flagged"])

    def test_sample_runs(self):
        path = fs.make_sample()
        import csv
        res = fs.scan(list(csv.DictReader(path.open())), dt.date(2027, 1, 31))
        self.assertEqual(sum(r["flagged"] for r in res), 2)


if __name__ == "__main__":
    unittest.main()
