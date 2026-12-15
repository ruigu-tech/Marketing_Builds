"""See what competitors changed in their ads since last week.

Compares two snapshots of competitors' active ads (for example, exports from
the Meta Ad Library) and reports:
  - new ads launched since the last snapshot (what they are testing)
  - ads that stopped (what probably failed)
  - ads still running longest (what probably works: nobody pays for a loser for months)
  - the words that show up most in their new hooks

Input CSV columns: ad_id, competitor, started (YYYY-MM-DD), format, body, landing_url

Usage:
    python ad_tracker.py sample_data/week_01.csv sample_data/week_02.csv --today 2027-01-14
"""
import argparse
import json
import csv
import datetime as dt
import re
import sys
from collections import Counter
from pathlib import Path

STOP = set("the a an and or to of for in on with your you our is it this that at be are from by as get just".split())


def load(path):
    return {r["ad_id"]: r for r in csv.DictReader(path.open(newline="", encoding="utf-8"))}


def compare(old, new, today):
    added = sorted((new[k] for k in new.keys() - old.keys()), key=lambda r: (r["started"], r["ad_id"]))
    stopped = sorted((old[k] for k in old.keys() - new.keys()), key=lambda r: (r["started"], r["ad_id"]))
    running = [dict(r, days=(today - dt.date.fromisoformat(r["started"])).days) for r in new.values()]
    running.sort(key=lambda r: -r["days"])
    hook_words = Counter()
    for r in added:
        first_line = re.split(r"[.!?\n]", r["body"])[0].lower()
        hook_words.update(w for w in re.findall(r"[a-z$0-9%']+", first_line) if w not in STOP and len(w) > 2)
    by_comp = Counter(r["competitor"] for r in new.values())
    new_by_comp = Counter(r["competitor"] for r in added)
    return {"added": added, "stopped": stopped, "longest": running[:5], "hook_words": hook_words.most_common(8),
            "by_competitor": by_comp, "new_by_competitor": new_by_comp}


def report(c):
    lines = ["# Competitor ad changes", "",
             f"{len(c['added'])} new ads, {len(c['stopped'])} stopped.", "",
             "| Competitor | Active ads | New this week |", "| --- | --- | --- |"]
    for comp, n in c["by_competitor"].most_common():
        lines.append(f"| {comp} | {n} | {c['new_by_competitor'].get(comp, 0)} |")
    lines += ["", "## Running longest (likely winners: study these)", "", "| Competitor | Days running | Format | Hook | Landing page |", "| --- | --- | --- | --- | --- |"]
    for r in c["longest"]:
        lines.append(f"| {r['competitor']} | {r['days']} | {r['format']} | {r['body'][:80]} | {r['landing_url']} |")
    if c["added"]:
        lines += ["", "## New ads (what they are testing)", ""] + [f"- **{r['competitor']}** ({r['format']}): {r['body'][:100]}" for r in c["added"]]
    if c["stopped"]:
        lines += ["", "## Stopped (probably did not work)", ""] + [f"- **{r['competitor']}** ({r['format']}), started {r['started']}: {r['body'][:100]}" for r in c["stopped"]]
    if c["hook_words"]:
        lines += ["", "Most common words in new hooks: " + ", ".join(f"{w} ({n})" for w, n in c["hook_words"])]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("old", type=Path)
    p.add_argument("new", type=Path)
    p.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    a = p.parse_args(argv)
    result = compare(load(a.old), load(a.new), a.today)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
