"""Watch a subscription offer for the two things that quietly kill it.

1. Same-day cancellations: people who subscribe and cancel within 24 hours.
   A rising rate means the offer attracts deal-hunters, not subscribers.
2. Reaching break-even: what share of each weekly cohort has paid for enough
   orders to cover what it cost to acquire them. Set the break-even order count
   (from offer-economics) and the share you need, and it raises the alarm.

Input CSV columns: subscription_id, created_at, cancelled_at (blank if active), orders_paid

Usage:
    python churn_monitor.py sample_data/subscriptions.csv --breakeven-orders 3 --required-share 0.35
    python churn_monitor.py --make-sample
"""
import argparse
import json
import csv
import datetime as dt
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _dt(v):
    return dt.datetime.fromisoformat(v) if v else None


def week_start(d):
    return (d - dt.timedelta(days=d.weekday())).date()


def analyse(rows, breakeven_orders, required_share, sdc_alarm=0.15):
    weeks = defaultdict(lambda: {"subs": 0, "sdc": 0, "cancelled": 0, "breakeven": 0})
    for r in rows:
        c, x = _dt(r["created_at"]), _dt(r.get("cancelled_at"))
        w = weeks[week_start(c)]
        w["subs"] += 1
        if x:
            w["cancelled"] += 1
            if x - c <= dt.timedelta(hours=24):
                w["sdc"] += 1
        if int(r["orders_paid"]) >= breakeven_orders:
            w["breakeven"] += 1
    out = []
    for wk in sorted(weeks):
        w = weeks[wk]
        out.append({"week": wk, "subs": w["subs"], "sdc_rate": w["sdc"] / w["subs"],
                    "churned": w["cancelled"] / w["subs"], "breakeven_share": w["breakeven"] / w["subs"]})
    alarms = []
    if len(out) >= 2 and out[-1]["sdc_rate"] >= sdc_alarm and out[-1]["sdc_rate"] > out[0]["sdc_rate"] * 1.5:
        alarms.append(f"Same-day cancellations are {out[-1]['sdc_rate']:.0%} in the latest week, up from {out[0]['sdc_rate']:.0%}. "
                      "Check whether the first-order offer is attracting deal-hunters.")
    # Only cohorts old enough to have had the chance to reach break-even count (about a month per order).
    for o in out:
        o["mature"] = (out[-1]["week"] - o["week"]).days >= 30 * (breakeven_orders - 1)
    mature = [o for o in out if o["mature"]]
    if mature:
        share = sum(o["breakeven_share"] * o["subs"] for o in mature) / sum(o["subs"] for o in mature)
        if share < required_share:
            alarms.append(f"Only {share:.0%} of mature cohorts reached {breakeven_orders} paid orders; the offer needs {required_share:.0%}. "
                          "At this rate the offer loses money. Change the offer or cut acquisition spend.")
    else:
        share = None
    return {"weeks": out, "alarms": alarms, "mature_breakeven_share": share,
            "breakeven_orders": breakeven_orders, "required_share": required_share}


def report(r):
    lines = ["# Subscription churn monitor", ""]
    if r["alarms"]:
        lines += ["## Alarms", ""] + [f"- **{a}**" for a in r["alarms"]] + [""]
    else:
        lines += ["No alarms.", ""]
    lines += [f"Break-even rule: {r['required_share']:.0%} of subscribers must pay for {r['breakeven_orders']}+ orders.", "",
              "A cohort is 'too new' until it has had about a month per order to reach break-even.", "",
              "| Week starting | New subs | Same-day cancel | Cancelled so far | Reached break-even |", "| --- | --- | --- | --- | --- |"]
    for w in r["weeks"]:
        lines.append(f"| {w['week']:%d %b %Y} | {w['subs']} | {w['sdc_rate']:.0%} | {w['churned']:.0%} | {f"{w['breakeven_share']:.0%}" if w['mature'] else 'too new'} |")
    return "\n".join(lines) + "\n"


def make_sample(path=HERE / "sample_data" / "subscriptions.csv"):
    rng = random.Random(21)
    rows, sid = [], 1
    start, end = dt.datetime(2026, 10, 5, 9), dt.datetime(2027, 1, 31, 23)
    for week in range(17):
        sdc_p = 0.08 + 0.012 * max(0, week - 8)        # a generous offer launched in week 9 attracts deal-hunters
        for _ in range(int(rng.uniform(60, 90) * (1.6 if week >= 9 else 1))):
            created = start + dt.timedelta(days=week * 7 + rng.random() * 7)
            if created > end:
                continue
            if rng.random() < sdc_p:
                cancelled, orders = created + dt.timedelta(hours=rng.uniform(1, 20)), 0
            else:
                months_alive = (end - created).days / 30
                life = rng.expovariate(1 / (4.5 if week < 9 else 2.2))
                orders = 1 + int(min(life, months_alive))
                cancelled = created + dt.timedelta(days=30 * life) if life < months_alive else None
            rows.append({"subscription_id": f"S{sid}", "created_at": created.isoformat(timespec="minutes"),
                         "cancelled_at": cancelled.isoformat(timespec="minutes") if cancelled else "", "orders_paid": orders})
            sid += 1
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return path


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("csv", nargs="?", type=Path)
    p.add_argument("--breakeven-orders", type=int, default=3)
    p.add_argument("--required-share", type=float, default=0.35)
    p.add_argument("--make-sample", action="store_true")
    a = p.parse_args(argv)
    if a.make_sample:
        print(f"Wrote {make_sample()}")
        return 0
    if not a.csv:
        p.error("give a subscriptions CSV, or --make-sample")
    rows = list(csv.DictReader(a.csv.open(newline="", encoding="utf-8")))
    r = analyse(rows, a.breakeven_orders, a.required_share)
    print(json.dumps(r, indent=2, default=str) if a.json else report(r))
    return 1 if r["alarms"] else 0


if __name__ == "__main__":
    sys.exit(main())
