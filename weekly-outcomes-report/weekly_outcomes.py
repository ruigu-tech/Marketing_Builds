"""A Friday report that shows what shipped, what slipped, and what has been slipping too long.

Teams plan well and lose track of the last mile: an item slips one week, then
two, and nobody escalates because the weekly plan is a list, not a tracked
backlog. This report fixes that by giving every open item an owner and an age:

  - shipped this week
  - committed this week but not done (slipped), with how many weeks it has carried over
  - blocked items and who is blocking
  - items past due
  - escalations: anything open longer than --escalate-days
  - follow-through per owner (done / committed): the team's dependability score

Input CSV columns: task, owner, status (todo, in progress, blocked, done),
committed_week (Monday's date), due, done_on, created, blocked_by (optional)

Usage:
    python weekly_outcomes.py sample_data/tasks.csv --week 2027-01-11 [--escalate-days 14]
"""
import argparse
import json
import csv
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path


def d(v):
    return dt.date.fromisoformat(v) if v else None


def build(rows, week, escalate_days=14):
    end = week + dt.timedelta(days=6)
    shipped, slipped, blocked, overdue, escalate = [], [], [], [], []
    per_owner = defaultdict(lambda: {"committed": 0, "done": 0})
    for r in rows:
        status = r["status"].strip().lower()
        done_on, due, created, committed = d(r.get("done_on")), d(r.get("due")), d(r.get("created")), d(r.get("committed_week"))
        is_open = status != "done"
        age = (end - created).days if created else 0
        if committed and committed <= week:
            if committed == week or is_open or (done_on and done_on >= week):
                per_owner[r["owner"]]["committed"] += 1
                if done_on and week <= done_on <= end:
                    per_owner[r["owner"]]["done"] += 1
        if done_on and week <= done_on <= end:
            shipped.append(r)
        if is_open and committed and committed <= week:
            carried = (week - committed).days // 7
            slipped.append({**r, "carried": carried, "age": age})
        if status == "blocked":
            blocked.append(r)
        if is_open and due and due <= end:
            overdue.append({**r, "late": (end - due).days})
        if is_open and age > escalate_days:
            escalate.append({**r, "age": age})
    committed_total = sum(o["committed"] for o in per_owner.values())
    done_total = sum(o["done"] for o in per_owner.values())
    return {"week": week, "shipped": shipped, "slipped": sorted(slipped, key=lambda x: -x["carried"]), "blocked": blocked,
            "overdue": sorted(overdue, key=lambda x: -x["late"]), "escalate": sorted(escalate, key=lambda x: -x["age"]),
            "per_owner": per_owner, "follow_through": done_total / committed_total if committed_total else 0,
            "escalate_days": escalate_days}


def report(r):
    lines = [f"# Weekly outcomes, week of {r['week']:%d %b %Y}", "",
             f"**Follow-through: {r['follow_through']:.0%}** of committed items done. "
             f"{len(r['shipped'])} shipped, {len(r['slipped'])} slipped, {len(r['blocked'])} blocked, {len(r['overdue'])} overdue.", ""]
    if r["escalate"]:
        lines += [f"## Escalate (open more than {r['escalate_days']} days)", ""]
        lines += [f"- **{x['task']}**: {x['owner']}, open {x['age']} days ({x['status']})" for x in r["escalate"]] + [""]
    lines += ["## Shipped", ""] + ([f"- {x['task']} ({x['owner']})" for x in r["shipped"]] or ["- Nothing marked done this week."]) + [""]
    if r["slipped"]:
        lines += ["## Slipped (committed, not done)", "", "| Task | Owner | Status | Weeks carried over | Age |", "| --- | --- | --- | --- | --- |"]
        lines += [f"| {x['task']} | {x['owner']} | {x['status']} | {x['carried']} | {x['age']} days |" for x in r["slipped"]] + [""]
    if r["blocked"]:
        lines += ["## Blocked", ""] + [f"- {x['task']} ({x['owner']}), waiting on {x.get('blocked_by') or 'not recorded'}" for x in r["blocked"]] + [""]
    if r["overdue"]:
        lines += ["## Past due", ""] + [f"- {x['task']} ({x['owner']}), {x['late']} days late" for x in r["overdue"]] + [""]
    lines += ["## Follow-through by owner", "", "| Owner | Committed | Done | Rate |", "| --- | --- | --- | --- |"]
    for o, v in sorted(r["per_owner"].items(), key=lambda kv: kv[1]["done"] / max(1, kv[1]["committed"])):
        lines.append(f"| {o} | {v['committed']} | {v['done']} | {v['done'] / max(1, v['committed']):.0%} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("csv", type=Path)
    p.add_argument("--week", type=dt.date.fromisoformat, required=True, help="Monday of the week to report")
    p.add_argument("--escalate-days", type=int, default=14)
    a = p.parse_args(argv)
    rows = list(csv.DictReader(a.csv.open(newline="", encoding="utf-8")))
    result = build(rows, a.week, a.escalate_days)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
