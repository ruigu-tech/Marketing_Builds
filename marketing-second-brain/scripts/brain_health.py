"""Check a second brain for gaps.

Reports:
  - decisions with no date, owner or source
  - conflicts that have been open longer than --max-open-days
  - feedback tags seen 3+ times with no matching rubric rule (proposed rubric additions)

Usage:
    python scripts/brain_health.py ./my-brain [--max-open-days 7] [--today 2027-01-20]
"""
import argparse
import json
import datetime as dt
import re
import sys
from collections import Counter
from pathlib import Path

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
RULE_TAG_RE = re.compile(r"^\s*-\s*\[([a-z0-9-]+)\]", re.MULTILINE)


def table_rows(text: str, first_header: str) -> list[list[str]]:
    """Return the body rows of the first markdown table whose first header cell matches."""
    rows, in_table = [], False
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            if in_table:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not in_table:
            if cells and cells[0].lower() == first_header.lower():
                in_table = True
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue
        rows.append(cells)
    return rows


def check_decisions(brain: Path) -> list[str]:
    problems = []
    for cells in table_rows((brain / "decisions-log.md").read_text(encoding="utf-8"), "Date"):
        if len(cells) < 4:
            problems.append(f"Malformed row: {' | '.join(cells)}")
            continue
        date, decision, who, source = cells[:4]
        if not DATE_RE.match(date):
            problems.append(f"No valid date: {decision[:60]}")
        if not who:
            problems.append(f"No owner: {decision[:60]}")
        if not source:
            problems.append(f"No source: {decision[:60]}")
    return problems


def check_conflicts(brain: Path, today: dt.date, max_days: int) -> list[str]:
    stale = []
    text = (brain / "open-conflicts.md").read_text(encoding="utf-8")
    for cells in table_rows(text, "#"):
        if len(cells) < 7 or cells[6].upper() != "OPEN":
            continue
        try:
            opened = dt.date.fromisoformat(cells[1])
        except ValueError:
            stale.append(f"{cells[0]} has no valid opened date")
            continue
        age = (today - opened).days
        if age > max_days:
            stale.append(f"{cells[0]} open {age} days: {cells[2]} (owner: {cells[5] or 'none'})")
    return stale


def proposed_rules(brain: Path, min_count: int = 3) -> list[tuple[str, int]]:
    rubric_tags = set()
    for rubric in (brain / "02_rubrics").glob("*.md"):
        rubric_tags.update(RULE_TAG_RE.findall(rubric.read_text(encoding="utf-8")))
    counts = Counter()
    for log in (brain / "03_feedback-data").glob("*.md"):
        for cells in table_rows(log.read_text(encoding="utf-8"), "Date"):
            if len(cells) >= 4 and cells[3]:
                counts[cells[3].lower()] += 1
    return [(tag, n) for tag, n in counts.most_common() if n >= min_count and tag not in rubric_tags]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    parser.add_argument("brain", type=Path)
    parser.add_argument("--max-open-days", type=int, default=7)
    parser.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    args = parser.parse_args(argv)

    decisions = check_decisions(args.brain)
    conflicts = check_conflicts(args.brain, args.today, args.max_open_days)
    rules = proposed_rules(args.brain)

    if args.json:
        print(json.dumps({"decisions": decisions, "stale_conflicts": conflicts, "proposed_rules": rules}, indent=2))
        return 1 if (decisions or conflicts) else 0
    print(f"Brain health for {args.brain}\n")
    print(f"Decisions missing a date, owner or source: {len(decisions)}")
    for p in decisions:
        print(f"  - {p}")
    print(f"\nConflicts open more than {args.max_open_days} days: {len(conflicts)}")
    for c in conflicts:
        print(f"  - {c}")
    print(f"\nProposed rubric additions (feedback tag seen 3+ times, no rubric rule): {len(rules)}")
    for tag, n in rules:
        print(f"  - [{tag}] seen {n} times")
    return 1 if (decisions or conflicts) else 0


if __name__ == "__main__":
    sys.exit(main())
