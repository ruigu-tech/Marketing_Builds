"""Build clean UTM links, and catch the messy ones that break attribution.

  build  makes one tracked link, lower-cased and hyphenated to your rules
  lint   checks a CSV of links (column: url) against rules.json and lists every problem

Usage:
    python utm_tool.py build https://example.com/coffee --source facebook --medium paid-social --campaign "Spring Launch" --content "VID morning ritual"
    python utm_tool.py lint sample_data/links.csv
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse, urlunparse

HERE = Path(__file__).resolve().parent
REQUIRED = ("utm_source", "utm_medium", "utm_campaign")
SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def slug(text):
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", text.strip().lower())).strip("-")


def build(url, source, medium, campaign, content=None, term=None):
    parts = urlparse(url)
    q = {k: v[0] for k, v in parse_qs(parts.query).items() if not k.startswith("utm_")}
    for k, v in (("utm_source", source), ("utm_medium", medium), ("utm_campaign", campaign), ("utm_content", content), ("utm_term", term)):
        if v:
            q[k] = slug(v)
    return urlunparse(parts._replace(query=urlencode(q)))


def lint(url, rules):
    problems = []
    raw = parse_qs(urlparse(url).query, keep_blank_values=True)
    for k in raw:
        if k.lower().startswith("utm_") and k != k.lower():
            problems.append(f"parameter name {k} should be lower case ({k.lower()})")
    q = {k.lower(): v for k, v in raw.items()}  # judge values even when the name is mis-cased
    for k in REQUIRED:
        if k not in q or not q[k][0]:
            problems.append(f"missing {k}")
    for k, vals in q.items():
        if not k.startswith("utm_"):
            continue
        v = vals[0]
        if v and not SLUG_RE.match(v):
            problems.append(f"{k}='{v}' should be lower case with hyphens, e.g. '{slug(v)}'")
    src, med = q.get("utm_source", [""])[0].lower(), q.get("utm_medium", [""])[0].lower()
    if src and rules.get("sources") and src not in rules["sources"]:
        problems.append(f"utm_source '{src}' is not on the approved list ({', '.join(rules['sources'])})")
    if med and rules.get("mediums") and med not in rules["mediums"]:
        problems.append(f"utm_medium '{med}' is not on the approved list ({', '.join(rules['mediums'])})")
    pair = rules.get("source_medium", {})
    if src in pair and med and med not in pair[src]:
        problems.append(f"'{src}' should use medium {' or '.join(pair[src])}, not '{med}'")
    return problems


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("url")
    for f in ("source", "medium", "campaign"):
        b.add_argument(f"--{f}", required=True)
    b.add_argument("--content")
    b.add_argument("--term")
    l = sub.add_parser("lint")
    l.add_argument("csv", type=Path)
    l.add_argument("--rules", type=Path, default=HERE / "rules.json")
    l.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    a = p.parse_args(argv)
    if a.cmd == "build":
        print(build(a.url, a.source, a.medium, a.campaign, a.content, a.term))
        return 0
    rules = json.loads(a.rules.read_text())
    rows = list(csv.DictReader(a.csv.open(newline="", encoding="utf-8")))
    if a.json:
        out = [{"url": r["url"], "problems": lint(r["url"], rules)} for r in rows]
        print(json.dumps(out, indent=2))
        return 1 if any(o["problems"] for o in out) else 0
    bad = 0
    print("# UTM lint\n")
    for i, r in enumerate(rows, 1):
        probs = lint(r["url"], rules)
        if probs:
            bad += 1
            print(f"{i}. {r['url']}")
            for pr in probs:
                print(f"   - {pr}")
    print(f"\n{bad} of {len(rows)} links have problems.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
