"""Rank headlines before you spend money testing them.

Scores each headline 1 to 5 on six things that predict whether a scrolling
reader stops: reader focus, specificity, benefit, clarity, length and hype.
The overall score is a geometric mean, so one weak area drags the whole
headline down; a headline cannot hide a fatal flaw behind one strength. Each
headline gets the single fix that would raise it most.

This is a first-pass filter for a long list, not a replacement for a test.

Usage:
    python headline_score.py sample_data/headlines.txt [--brand Northwind]
    python headline_score.py --json sample_data/headlines.txt
    pbpaste | python headline_score.py -
"""
import argparse
import json
import math
import re
import sys
from pathlib import Path

BENEFIT = {"save", "saves", "free", "fresh", "easy", "faster", "never", "without", "better", "results", "finally",
           "stop", "skip", "more", "less", "under", "only", "every", "guaranteed", "delivered", "own", "today"}
HYPE = {"revolutionary", "amazing", "incredible", "best", "ultimate", "game-changer", "unbelievable", "world-class",
        "premium", "innovative", "cutting-edge", "unleash", "elevate", "transform", "discover", "journey", "seamless"}
READER = {"you", "your", "you're", "yours"}
SELF = {"we", "our", "us", "we're"}
FIXES = {
    "reader": "Speak to the reader: put 'you' or their problem in it, not the brand.",
    "specific": "Add a concrete detail: a number, price, time or named thing.",
    "benefit": "Say what the reader gets or avoids.",
    "clarity": "Use shorter, plainer words.",
    "length": "Aim for 5 to 12 words.",
    "hype": "Cut the hype words; show the claim instead.",
}


def words(text):
    return re.findall(r"[a-z0-9$%'\-]+", text.lower())


def score(headline, brand=None):
    w = words(headline)
    n = len(w)
    s = {}
    reader_hits = sum(x in READER for x in w)
    self_hits = sum(x in SELF for x in w) + (1 if brand and w and w[0] == brand.lower() else 0)
    s["reader"] = 5 if reader_hits and not self_hits else 4 if reader_hits else 2 if self_hits else 3
    specific = len(re.findall(r"\d|\$|%", headline)) + sum(x in {"minutes", "days", "weeks", "cup", "per"} for x in w)
    s["specific"] = min(5, 2 + specific)
    s["benefit"] = min(5, 2 + sum(x in BENEFIT for x in w))
    avg = sum(len(x) for x in w) / n if n else 0
    s["clarity"] = 5 if avg <= 5 else 4 if avg <= 6 else 3 if avg <= 7 else 2
    s["length"] = 5 if 5 <= n <= 12 else 4 if 3 <= n <= 15 else 2
    s["hype"] = max(1, 5 - 2 * sum(x in HYPE for x in w))
    total = math.exp(sum(math.log(v) for v in s.values()) / len(s))
    weakest = min(s, key=s.get)
    return {"headline": headline, "parts": s, "score": round((total - 1) / 4 * 100),
            "fix": "Strong. Test it." if total >= 4.4 or s[weakest] >= 4 else FIXES[weakest]}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("file", help="One headline per line, or - for stdin")
    p.add_argument("--brand", help="Brand name, so brand-first headlines are marked down")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.file == "-" else Path(a.file).read_text(encoding="utf-8")
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    results = sorted((score(l, a.brand) for l in lines), key=lambda r: -r["score"])
    if a.json:
        print(json.dumps(results, indent=2))
        return 0
    print("# Headline scores\n")
    print("| Rank | Score | Headline | Fix first |\n| --- | --- | --- | --- |")
    for i, r in enumerate(results, 1):
        print(f"| {i} | {r['score']} | {r['headline']} | {r['fix']} |")
    print("\nScore 0 to 100: geometric mean of reader focus, specificity, benefit, clarity, length and hype.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
