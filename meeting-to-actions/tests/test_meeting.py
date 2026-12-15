import datetime as dt
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from meeting_actions import due_from, extract  # noqa: E402

MON = dt.date(2027, 1, 11)


class MeetingTests(unittest.TestCase):
    def test_due_dates(self):
        self.assertEqual(due_from("by Wednesday", MON), dt.date(2027, 1, 13))
        self.assertEqual(due_from("tomorrow", MON), dt.date(2027, 1, 12))
        self.assertEqual(due_from("by end of week", MON), dt.date(2027, 1, 15))
        self.assertIsNone(due_from("soon", MON))

    def test_owners_and_decisions(self):
        text = "Ana: I'll send the report on Friday.\nBen: Ana, can you also add the chart?\nAna: We decided to pause TikTok spend."
        r = extract(text, MON)
        owners = [t["owner"] for t in r["tasks"]]
        self.assertEqual(owners, ["Ana", "Ana"])
        self.assertEqual(r["tasks"][0]["due"], dt.date(2027, 1, 15))
        self.assertEqual(len(r["decisions"]), 1)

    def test_sample(self):
        r = extract((ROOT / "sample_data" / "standup.txt").read_text(), MON)
        self.assertEqual(len(r["tasks"]), 6)
        self.assertEqual(len(r["decisions"]), 2)


if __name__ == "__main__":
    unittest.main()
