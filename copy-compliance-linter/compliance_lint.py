"""Catch risky claims in ad, email and landing page copy before a platform or regulator does.

Checks copy against rules.json: unproven health claims, income and money
promises, unsupported superlatives, wording that calls out personal attributes
(which Meta rejects), fake urgency, and your own banned phrases. Each hit shows
the line, why it's risky and what to write instead.

This is a first check, not legal advice. Anything regulated still goes to a
qualified reviewer.

Usage:
    python compliance_lint.py sample_data/ad_copy.txt [more files...] [--rules rules.json]
    cat draft.txt | python compliance_lint.py -           # read from stdin
    python compliance_lint.py --json draft.txt            # machine-readable
    python compliance_lint.py --strict draft.txt          # exit 1 on any hit, not just high risk

Add "compliance-ignore" anywhere on a line to skip it (for an approved, documented claim).
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORDER = {"high": 0, "medium": 1, "low": 2}


def load_rules(path):
    rules = json.loads(path.read_text(encoding="utf-8"))
    for r in rules:
        r["re"] = re.compile(r["pattern"], re.IGNORECASE)
    return rules


def lint(text, rules):
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        if "compliance-ignore" in line:
            continue
        for r in rules:
            for m in r["re"].finditer(line):
                hits.append({"line": n, "match": m.group(0), "category": r["category"], "severity": r["severity"],
                             "why": r["why"], "instead": r["instead"], "text": line.strip()})
    return sorted(hits, key=lambda h: (ORDER[h["severity"]], h["line"]))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+", help="Files to check, or - for stdin")
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    p.add_argument("--strict", action="store_true", help="Exit 1 on any hit, not only high risk")
    p.add_argument("--rules", type=Path, default=HERE / "rules.json")
    a = p.parse_args(argv)
    rules = load_rules(a.rules)
    worst, all_hits = None, {}
    for f in a.files:
        text = sys.stdin.read() if f == "-" else Path(f).read_text(encoding="utf-8")
        name = "stdin" if f == "-" else Path(f).name
        hits = lint(text, rules)
        all_hits[name] = hits
        if hits:
            top = min(ORDER[h["severity"]] for h in hits)
            worst = top if worst is None else min(worst, top)
        if a.json:
            continue
        print(f"# Compliance check: {name}\n")
        if not hits:
            print("No issues found.\n")
            continue
        counts = {s: sum(h["severity"] == s for h in hits) for s in ORDER}
        print(", ".join(f"{v} {k}" for k, v in counts.items() if v) + " risk issue(s).\n")
        print("| Line | Risk | Found | Why it's risky | Write instead |\n| --- | --- | --- | --- | --- |")
        for h in hits:
            print(f"| {h['line']} | {h['severity']} | \"{h['match']}\" | {h['why']} | {h['instead']} |")
        print()
    if a.json:
        print(json.dumps(all_hits, indent=2))
    if worst is None:
        return 0
    return 1 if (a.strict or worst == 0) else 0


if __name__ == "__main__":
    sys.exit(main())
