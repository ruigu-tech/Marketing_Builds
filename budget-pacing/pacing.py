"""Are we on track to spend the month's budget? Per channel, in seconds.

Reads the month's plan and daily spend, then shows spend to date, where spend
should be by now, pace, the month-end forecast at the current rate, and the
daily budget that lands each channel on plan.

Input:
  plan.csv   channel, monthly_budget
  spend.csv  date, channel, spend

Usage:
    python pacing.py sample_data/plan.csv sample_data/spend.csv --today 2027-01-18
"""
import argparse
import json
import calendar
import csv
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path


def pace(plan, spend_rows, today):
    days_in_month = calendar.monthrange(today.year, today.month)[1]
    elapsed = today.day  # include today as a full day
    remaining = days_in_month - elapsed
    spent = defaultdict(float)
    for r in spend_rows:
        d = dt.date.fromisoformat(r["date"])
        if d.year == today.year and d.month == today.month and d <= today:
            spent[r["channel"]] += float(r["spend"])
    out = []
    for ch, budget in plan.items():
        s = spent.get(ch, 0.0)
        expected = budget * elapsed / days_in_month
        forecast = s / elapsed * days_in_month if elapsed else 0
        needed = (budget - s) / remaining if remaining else 0
        ratio = s / expected if expected else 0
        status = "on pace" if 0.9 <= ratio <= 1.1 else ("over" if ratio > 1.1 else "under")
        out.append({"channel": ch, "budget": budget, "spent": round(s, 2), "expected": round(expected, 2),
                    "pace": round(ratio, 2), "forecast": round(forecast, 2), "daily_needed": round(max(needed, 0), 2),
                    "status": status})
    return {"today": today, "days_in_month": days_in_month, "remaining": remaining, "rows": out}


def report(r):
    rows = r["rows"]
    tb, ts, tf = sum(x["budget"] for x in rows), sum(x["spent"] for x in rows), sum(x["forecast"] for x in rows)
    lines = [f"# Budget pacing, {r['today']:%d %B %Y}", "",
             f"Day {r['today'].day} of {r['days_in_month']}. Spent ${ts:,.0f} of ${tb:,.0f}. At this rate the month ends at ${tf:,.0f} ({tf / tb:.0%} of plan).", "",
             "| Channel | Budget | Spent | Should have spent | Pace | Month-end forecast | Daily budget to land on plan |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for x in sorted(rows, key=lambda x: abs(1 - x["pace"]), reverse=True):
        flag = "" if x["status"] == "on pace" else f" ({x['status']})"
        lines.append(f"| {x['channel']} | ${x['budget']:,.0f} | ${x['spent']:,.0f} | ${x['expected']:,.0f} | {x['pace']:.0%}{flag} | ${x['forecast']:,.0f} | ${x['daily_needed']:,.0f} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("plan", type=Path)
    p.add_argument("spend", type=Path)
    p.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    a = p.parse_args(argv)
    plan = {r["channel"]: float(r["monthly_budget"]) for r in csv.DictReader(a.plan.open(newline=""))}
    spend = list(csv.DictReader(a.spend.open(newline="")))
    result = pace(plan, spend, a.today)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
