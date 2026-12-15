"""Turn reviews and comments into themes, objections and quotes you can use.

Reads a CSV of customer text (reviews, ad comments, survey answers, support
tickets). Tags each one with themes, scores its sentiment, and pulls out the
questions people ask and the objections they raise. The report ranks themes by
volume and by how negative they are, with a short real quote for each: copy
the quotes into ads, and turn the questions into an FAQ.

Input CSV columns: source, date, text (rating optional, 1 to 5)

Usage:
    python voc_mine.py sample_data/comments.csv [--themes themes.json]
"""
import argparse
import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
POSITIVE = {"love", "loved", "great", "amazing", "delicious", "fresh", "best", "perfect", "easy", "fast", "smooth",
            "recommend", "happy", "worth", "favourite", "favorite", "excellent", "good", "tasty", "nice"}
NEGATIVE = {"bad", "late", "stale", "bitter", "expensive", "pricey", "broken", "never", "slow", "worst", "hate",
            "disappointed", "refund", "cancel", "hard", "confusing", "missing", "wrong", "burnt", "sour", "rude"}
NEGATORS = {"not", "no", "never", "isn't", "wasn't", "don't", "didn't", "doesn't", "can't", "won't"}
OBJECTION_RE = re.compile(r"\b(too (expensive|pricey|much)|not sure|worried|but |can i cancel|is it worth|scam|catch|hidden fee)", re.I)


def sentiment(text, rating=None):
    if rating:
        r = float(rating)
        return "positive" if r >= 4 else "negative" if r <= 2 else "neutral"
    toks = re.findall(r"[a-z']+", text.lower())
    score = 0
    for i, t in enumerate(toks):
        flip = -1 if i and toks[i - 1] in NEGATORS else 1
        if t in POSITIVE:
            score += flip
        elif t in NEGATIVE and t != "never":
            score -= flip
    return "positive" if score > 0 else "negative" if score < 0 else "neutral"


def mine(rows, themes):
    by_theme = defaultdict(lambda: {"count": 0, "negative": 0, "positive": 0, "quotes": []})
    questions, objections = [], []
    for r in rows:
        text = " ".join(r["text"].split())
        low = text.lower()
        mood = sentiment(text, r.get("rating") or None)
        tags = [t for t, kws in themes.items() if any(k in low for k in kws)] or ["other"]
        for t in tags:
            b = by_theme[t]
            b["count"] += 1
            b[mood] = b.get(mood, 0) + 1
            if len(text.split()) <= 25:
                b["quotes"].append((mood, text))
        if "?" in text:
            questions.append(text)
        if OBJECTION_RE.search(text):
            objections.append(text)
    total = len(rows)
    table = []
    for t, b in by_theme.items():
        pos_q = [q for m, q in b["quotes"] if m == "positive"]
        neg_q = [q for m, q in b["quotes"] if m == "negative"]
        table.append({"theme": t, "count": b["count"], "share": b["count"] / total, "negative": b["negative"] / b["count"],
                      "best_quote": pos_q[0] if pos_q else "", "worst_quote": neg_q[0] if neg_q else ""})
    table.sort(key=lambda x: -x["count"])
    return {"total": total, "themes": table, "questions": questions, "objections": objections}


def report(r):
    lines = ["# Voice of customer", "", f"{r['total']} comments analysed.", "",
             "| Theme | Mentions | Share | Negative | Quote to use | Complaint to fix |", "| --- | --- | --- | --- | --- | --- |"]
    for t in r["themes"]:
        lines.append(f"| {t['theme']} | {t['count']} | {t['share']:.0%} | {t['negative']:.0%} | {t['best_quote']} | {t['worst_quote']} |")
    hot = max((t for t in r["themes"] if t["count"] >= 3), key=lambda t: t["negative"], default=None)
    if hot and hot["negative"] > 0:
        lines += ["", f"Most negative theme: **{hot['theme']}** ({hot['negative']:.0%} negative). Fix it or answer it in ads and on the product page."]
    if r["objections"]:
        lines += ["", "## Objections (answer these in ads and on the page)", ""] + [f"- {o}" for o in r["objections"]]
    if r["questions"]:
        lines += ["", "## Questions people ask (your FAQ)", ""] + [f"- {q}" for q in r["questions"]]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("csv", type=Path)
    p.add_argument("--themes", type=Path, default=HERE / "themes.json")
    a = p.parse_args(argv)
    rows = list(csv.DictReader(a.csv.open(newline="", encoding="utf-8")))
    result = mine(rows, json.loads(a.themes.read_text()))
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
