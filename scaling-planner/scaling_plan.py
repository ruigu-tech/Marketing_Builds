"""Plan how to raise a campaign's budget without breaking it.

Gives a day-by-day budget schedule, says whether to scale vertically (raise the
budget) or horizontally (duplicate into new audiences), and writes the stop
rules to check at every step.

Usage:
    python scaling_plan.py --current 200 --target 1000 --cpa 24 --target-cpa 30 --frequency 1.8
    python scaling_plan.py --current 200 --target 1000 --cpa 24 --target-cpa 30 --step 0.2 --every 3 --start 2027-02-01
"""
import argparse
import json
import datetime as dt
import math
import sys


def choose_method(current, target, frequency):
    if frequency >= 2.5:
        return "horizontal", f"Frequency is {frequency:.1f}: the audience is close to saturated. Duplicate into new audiences instead of pushing more budget at the same people."
    if target / current > 4:
        return "both", f"A {target / current:.0f}x increase is too big for one ad set. Raise this one step by step and launch 1 to 2 duplicates into new audiences."
    return "vertical", "Headroom is fine. Raise this campaign's budget in steps."


def schedule(current, target, step=0.2, every=3, start=None):
    start = start or dt.date.today()
    rows, budget, day = [], current, 0
    while budget < target:
        rows.append({"date": start + dt.timedelta(days=day), "budget": round(budget, 2)})
        budget = min(target, budget * (1 + step))
        day += every
    rows.append({"date": start + dt.timedelta(days=day), "budget": round(target, 2)})
    return rows


def plan(current, target, cpa, target_cpa, frequency, step=0.2, every=3, start=None):
    if cpa > target_cpa:
        return {"ready": False, "why": f"CPA ${cpa:.0f} is above target ${target_cpa:.0f}. Fix efficiency before adding budget."}
    method, why = choose_method(current, target, frequency)
    rows = schedule(current, target, step, every, start)
    return {
        "ready": True, "method": method, "why": why, "rows": rows,
        "days": (rows[-1]["date"] - rows[0]["date"]).days,
        "stop_rules": [
            f"Step back to the previous budget if 3-day CPA goes above ${target_cpa * 1.3:.0f} (1.3x target).",
            f"Pause the next step if CPA is between ${target_cpa:.0f} and ${target_cpa * 1.3:.0f}; wait 3 more days.",
            "Pause the next step if frequency passes 3.0 in the last 7 days.",
            "Never raise the budget during a learning phase or within 72 hours of a creative change.",
        ],
    }


def report(p, current, target):
    if not p["ready"]:
        return f"# Scaling plan\n\nNot ready to scale. {p['why']}\n"
    lines = ["# Scaling plan", "", f"From ${current:,.0f} to ${target:,.0f} a day over {p['days']} days. Method: **{p['method']}**. {p['why']}", "",
             "| Date | Daily budget | Check before raising |", "| --- | --- | --- |"]
    for i, r in enumerate(p["rows"]):
        check = "Baseline" if i == 0 else "3-day CPA and frequency inside the stop rules"
        lines.append(f"| {r['date']:%a %d %b} | ${r['budget']:,.0f} | {check} |")
    lines += ["", "## Stop rules", ""] + [f"- {s}" for s in p["stop_rules"]]
    return "\n".join(lines) + "\n"


def main(argv=None):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    a.add_argument("--current", type=float, required=True, help="Current daily budget")
    a.add_argument("--target", type=float, required=True, help="Target daily budget")
    a.add_argument("--cpa", type=float, required=True, help="Current 7-day CPA")
    a.add_argument("--target-cpa", type=float, required=True)
    a.add_argument("--frequency", type=float, default=1.5, help="7-day frequency")
    a.add_argument("--step", type=float, default=0.2, help="Raise per step, e.g. 0.2 = 20%%")
    a.add_argument("--every", type=int, default=3, help="Days between steps")
    a.add_argument("--start", type=dt.date.fromisoformat)
    x = a.parse_args(argv)
    result = plan(x.current, x.target, x.cpa, x.target_cpa, x.frequency, x.step, x.every, x.start)
    print(json.dumps(result, indent=2, default=str) if x.json else report(result, x.current, x.target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
