"""Audit a landing page for the basics that cost conversions and tracking.

Checks the page title, meta description, mobile viewport, H1, image alt text,
calls to action (and how far down the first one sits), social proof, tracking
pixels, share previews, broken links and page weight. Outputs a scored
Markdown report with fixes in priority order.

Usage:
    python lp_audit.py sample_data/landing_page.html
    python lp_audit.py https://example.com --out lp-audit.md
"""
import argparse
import json
import re
import sys
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

CTA_WORDS = ("shop", "buy", "start", "get", "try", "order", "subscribe", "book", "claim", "join", "reserve")
PROOF_WORDS = ("review", "rated", "stars", "customers", "testimonial", "★")
PIXELS = {
    "Meta Pixel": ("fbq(", "connect.facebook.net"),
    "Google Analytics / Tag": ("gtag(", "googletagmanager.com/gtag", "google-analytics.com"),
    "Google Tag Manager": ("googletagmanager.com/gtm.js", "gtm.start"),
    "TikTok Pixel": ("analytics.tiktok.com", "ttq."),
}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title, self.meta, self.h1, self.imgs, self.links, self.scripts = "", {}, [], [], [], []
        self.buttons, self.text_chunks, self._in = [], [], []
        self.first_cta_at = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self._in.append(tag)
        if tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "a":
            self.links.append(a)
        elif tag == "script" and a.get("src"):
            self.scripts.append(a["src"])

    def handle_endtag(self, tag):
        if tag in self._in:
            while self._in and self._in.pop() != tag:
                pass

    def handle_data(self, data):
        text = data.strip()
        if not text:
            return
        current = self._in[-1] if self._in else ""
        if current == "title":
            self.title += text
        elif current == "h1":
            self.h1.append(text)
        if current in ("script", "style", "title"):
            return
        words_before = sum(len(t.split()) for t in self.text_chunks)
        in_chrome = any(t in self._in for t in ("header", "nav", "footer"))  # menus are not calls to action
        if current in ("a", "button") and not in_chrome and any(w in text.lower() for w in CTA_WORDS):
            self.buttons.append(text)
            if self.first_cta_at is None:
                self.first_cta_at = words_before
        self.text_chunks.append(text)


def fetch(source: str) -> str:
    if re.match(r"https?://", source):
        req = urllib.request.Request(source, headers={"User-Agent": "Mozilla/5.0 (lp-audit)"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.read().decode("utf-8", errors="replace")
    return Path(source).read_text(encoding="utf-8")


def audit(html: str) -> dict:
    p = PageParser()
    p.feed(html)
    low = html.lower()
    text = " ".join(p.text_chunks).lower()
    checks = []

    def add(name, ok, weight, fix, detail=""):
        checks.append({"name": name, "ok": ok, "weight": weight, "fix": fix, "detail": detail})

    add("Call to action near the top", p.first_cta_at is not None and p.first_cta_at <= 60, 15,
        "Put the main call to action in the first screen, right under the headline.",
        "none found" if p.first_cta_at is None else f"first one after {p.first_cta_at} words")
    add("One main call to action", 1 <= len(set(p.buttons)) <= 2, 8,
        "Pick one main action. Move secondary options lower or into the menu.",
        f"{len(set(p.buttons))} different: {', '.join(sorted(set(p.buttons)))}" if p.buttons else "none")
    add("Exactly one H1", len(p.h1) == 1, 8, "Use one H1 that states the benefit.", f"{len(p.h1)} found")
    add("Social proof on the page", any(w in text for w in PROOF_WORDS), 10,
        "Add a customer quote, rating or review count near the call to action.")
    found = [name for name, sigs in PIXELS.items() if any(s in low for s in sigs)]
    add("Meta Pixel installed", "Meta Pixel" in found, 12, "Install the Meta Pixel so ad conversions are counted.",
        f"found: {', '.join(found) or 'none'}")
    add("Analytics installed", any(n in found for n in ("Google Analytics / Tag", "Google Tag Manager")), 10,
        "Install GA4 (directly or through Tag Manager).")
    add("Mobile viewport tag", "viewport" in p.meta, 10, "Add <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">.")
    add("Title length 30 to 60 characters", 30 <= len(p.title) <= 60, 5, "Write a 30 to 60 character title with the product and benefit.",
        f"{len(p.title)} characters: \"{p.title}\"")
    desc = p.meta.get("description", "")
    add("Meta description 70 to 160 characters", 70 <= len(desc) <= 160, 4, "Add a 70 to 160 character meta description.",
        f"{len(desc)} characters")
    missing_alt = [i.get("src", "?") for i in p.imgs if not i.get("alt")]
    add("Images have alt text", not missing_alt, 4, "Add alt text to every image.",
        f"missing on: {', '.join(missing_alt)}" if missing_alt else "")
    add("Share preview (Open Graph)", "og:image" in p.meta and "og:title" in p.meta, 4,
        "Add og:title and og:image so links shared on WhatsApp and social look right.")
    dead = [a.get("href") for a in p.links if a.get("href", None) in ("", "#")]
    add("No empty or '#' links", not dead, 4, "Point every link somewhere real.", f"{len(dead)} found" if dead else "")
    kb = len(html.encode("utf-8")) / 1024
    add("Few third-party scripts", len(p.scripts) <= 5, 4, "Remove scripts you do not need; each one slows the page.",
        f"{len(p.scripts)} external scripts, HTML {kb:.0f} KB")

    total = sum(c["weight"] for c in checks)
    score = round(sum(c["weight"] for c in checks if c["ok"]) / total * 100)
    fixes = sorted([c for c in checks if not c["ok"]], key=lambda c: -c["weight"])
    return {"score": score, "checks": checks, "fixes": fixes}


def to_markdown(report: dict, source: str) -> str:
    out = [f"# Landing page audit: {source}", "", f"**Score: {report['score']} / 100**", "", "## Fix first", ""]
    if not report["fixes"]:
        out.append("Every check passed.")
    for i, c in enumerate(report["fixes"], 1):
        detail = f" ({c['detail']})" if c["detail"] else ""
        out.append(f"{i}. **{c['name']}**{detail}. {c['fix']}")
    out += ["", "## All checks", "", "| Check | Result | Detail |", "| --- | --- | --- |"]
    for c in report["checks"]:
        out.append(f"| {c['name']} | {'Pass' if c['ok'] else 'Fix'} | {c['detail']} |")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("source", help="A URL or a local HTML file")
    p.add_argument("--out", type=Path)
    a = p.parse_args(argv)
    report = audit(fetch(a.source))
    if a.json:
        print(json.dumps(report, indent=2, default=str))
        return 0
    md = to_markdown(report, a.source)
    if a.out:
        a.out.write_text(md, encoding="utf-8")
        print(f"Score {report['score']}/100. Report written to {a.out}")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
