import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import klaviyo_audit  # noqa: E402
import lp_audit  # noqa: E402

CHECKLIST = json.loads((ROOT / "checklists" / "klaviyo_flows.json").read_text())


class KlaviyoTests(unittest.TestCase):
    def test_sample_scores_and_priorities(self):
        export = json.loads((ROOT / "sample_data" / "klaviyo_flows.json").read_text())
        report = klaviyo_audit.audit(export, CHECKLIST)
        status = {r["id"]: r["status"] for r in report["results"]}
        self.assertEqual(status["abandoned_checkout"], "ok")
        self.assertEqual(status["winback"], "missing")
        self.assertEqual(status["post_purchase"], "draft")
        self.assertEqual(report["fixes"][0]["id"], "post_purchase")  # most points lost
        self.assertTrue(0 < report["score"] < 100)

    def test_perfect_account(self):
        flows = [{"name": c["match"][0], "status": "live", "messages": [{}] * c["min_messages"]} for c in CHECKLIST]
        self.assertEqual(klaviyo_audit.audit({"flows": flows}, CHECKLIST)["score"], 100)


class LandingPageTests(unittest.TestCase):
    def test_sample_page_issues(self):
        report = lp_audit.audit((ROOT / "sample_data" / "landing_page.html").read_text())
        failed = {c["name"] for c in report["fixes"]}
        self.assertIn("Exactly one H1", failed)
        self.assertIn("Meta Pixel installed", failed)
        self.assertNotIn("Analytics installed", failed)

    def test_good_page_passes_core_checks(self):
        html = """<html><head><title>Fresh coffee delivered every two weeks | Northwind</title>
        <meta name="viewport" content="width=device-width"><meta name="description" content="%s">
        <meta property="og:title" content="x"><meta property="og:image" content="x.jpg">
        <script>fbq('init','1');gtag('config','G-1');</script></head>
        <body><h1>Never run out of good coffee</h1><a href="/s">Start my subscription</a>
        <p>Rated 4.8 stars by 2,000 customers</p><img src="a.jpg" alt="beans"></body></html>""" % ("x" * 100)
        report = lp_audit.audit(html)
        self.assertEqual(report["score"], 100, [c["name"] for c in report["fixes"]])


if __name__ == "__main__":
    unittest.main()
