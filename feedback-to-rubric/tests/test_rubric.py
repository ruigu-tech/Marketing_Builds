import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rubric_builder import build_rubric, extract_never_say, load_themes, read_feedback, tag_comment  # noqa: E402
from review_draft import review  # noqa: E402


class RubricTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.themes = load_themes()
        cls.rows = read_feedback(ROOT / "sample_data" / "feedback.csv")
        cls.rubric = build_rubric(cls.rows, cls.themes, min_count=3)

    def test_tags_comment(self):
        self.assertIn("hook", tag_comment("Lead with the problem in the first line", self.themes))
        self.assertEqual(tag_comment("Love it.", self.themes), [])

    def test_never_say_extraction(self):
        self.assertEqual(extract_never_say('Remove "organic". Not approved.'), ["organic"])
        self.assertEqual(extract_never_say("Looks good"), [])

    def test_rule_needs_min_count(self):
        ad_tags = {r["tag"] for r in self.rubric["asset_types"]["ad"]["rules"]}
        self.assertIn("price", ad_tags)
        self.assertNotIn("tone", ad_tags)  # raised once: watch list only

    def test_sent_back_rate(self):
        ad = self.rubric["asset_types"]["ad"]
        self.assertEqual((ad["reviewed"], ad["sent_back"]), (15, 12))

    def test_review_flags_banned_phrase_and_passes_good_draft(self):
        before = (ROOT / "sample_data" / "draft_before.txt").read_text()
        after = (ROOT / "sample_data" / "draft_after.txt").read_text()
        bad = {r["tag"]: r["result"] for r in review(self.rubric, before, "ad")}
        good = review(self.rubric, after, "ad")
        self.assertEqual(bad["never-say"], "fail")
        self.assertFalse([r for r in good if r["result"] in ("fail", "fix")])


if __name__ == "__main__":
    unittest.main()
