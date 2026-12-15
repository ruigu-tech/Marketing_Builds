"""Cohort retention and lifetime value from a plain orders export.

Groups customers by the month of their first order, then shows what share came
back in each later month, how much revenue each cohort's customers have spent
so far (the LTV curve), the overall repeat rate and the median days to a second order.

Input CSV columns: order_id, customer_id, created_at (YYYY-MM-DD), total

Usage:
    python cohort_ltv.py sample_data/orders.csv [--months 6]
    python cohort_ltv.py --make-sample
"""
import argparse
import json
import csv
import datetime as dt
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def month_index(d):
    return d.year * 12 + d.month - 1


def label(idx):
    return f"{idx // 12}-{idx % 12 + 1:02d}"


def analyse(rows, months=6):
    orders = defaultdict(list)
    for r in rows:
        orders[r["customer_id"]].append((dt.date.fromisoformat(r["created_at"][:10]), float(r["total"])))
    last_month = max(month_index(d) for o in orders.values() for d, _ in o)
    cohorts = defaultdict(lambda: {"customers": 0, "active": defaultdict(int), "revenue": defaultdict(float)})
    gaps, repeaters = [], 0
    for cust, os_ in orders.items():
        os_.sort()
        first = month_index(os_[0][0])
        c = cohorts[first]
        c["customers"] += 1
        seen = set()
        for d, total in os_:
            k = month_index(d) - first
            c["revenue"][k] += total
            if k not in seen:
                c["active"][k] += 1
                seen.add(k)
        if len(os_) > 1:
            repeaters += 1
            gaps.append((os_[1][0] - os_[0][0]).days)
    table = []
    for first in sorted(cohorts):
        c = cohorts[first]
        age = last_month - first
        retention = [c["active"][k] / c["customers"] if k <= age else None for k in range(months + 1)]
        cum, ltv = 0.0, []
        for k in range(months + 1):
            cum += c["revenue"][k]
            ltv.append(cum / c["customers"] if k <= age else None)
        table.append({"cohort": label(first), "customers": c["customers"], "retention": retention, "ltv": ltv})
    n = len(orders)
    return {"cohorts": table, "customers": n, "repeat_rate": repeaters / n if n else 0,
            "median_days_to_2nd": statistics.median(gaps) if gaps else None, "months": months}


def report(r):
    m = r["months"]
    fmt = lambda v, f: "" if v is None else f(v)  # noqa: E731
    hdr = "| Cohort | Customers | " + " | ".join(f"M{k}" for k in range(m + 1)) + " |"
    sep = "| --- " * (m + 3) + "|"
    lines = ["# Cohort retention and LTV", "",
             f"{r['customers']:,} customers. {r['repeat_rate']:.0%} ordered more than once. "
             + (f"Median {r['median_days_to_2nd']:.0f} days to the second order." if r["median_days_to_2nd"] else ""), "",
             "## Share of customers ordering in each month after their first", "", hdr, sep]
    for c in r["cohorts"]:
        lines.append(f"| {c['cohort']} | {c['customers']} | " + " | ".join(fmt(v, lambda x: f"{x:.0%}") for v in c["retention"]) + " |")
    lines += ["", "## Revenue per customer so far (LTV curve)", "", hdr, sep]
    for c in r["cohorts"]:
        lines.append(f"| {c['cohort']} | {c['customers']} | " + " | ".join(fmt(v, lambda x: f"${x:,.0f}") for v in c["ltv"]) + " |")
    lines += ["", "M0 is the month of the first order. Blank cells: the cohort is not that old yet."]
    return "\n".join(lines) + "\n"


def make_sample(path=HERE / "sample_data" / "orders.csv"):
    rng = random.Random(11)
    rows, oid = [], 1000
    start = dt.date(2026, 7, 1)
    end = dt.date(2027, 1, 31)
    for cust in range(1, 901):
        first = start + dt.timedelta(days=int(rng.random() ** 0.8 * 210))
        d, p_return = first, 0.42 if first.month in (9, 10) else 0.33  # autumn cohorts were stronger
        while d <= end:
            oid += 1
            rows.append({"order_id": oid, "customer_id": f"C{cust}", "created_at": d.isoformat(),
                         "total": round(rng.uniform(38, 72), 2)})
            if rng.random() > p_return:
                break
            d += dt.timedelta(days=int(rng.gauss(32, 9)))
            p_return = min(0.8, p_return + 0.12)
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: r["created_at"]))
    return path


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("csv", nargs="?", type=Path)
    p.add_argument("--months", type=int, default=6)
    p.add_argument("--make-sample", action="store_true")
    a = p.parse_args(argv)
    if a.make_sample:
        print(f"Wrote {make_sample()}")
        return 0
    if not a.csv:
        p.error("give an orders CSV, or --make-sample")
    result = analyse(list(csv.DictReader(a.csv.open(newline="", encoding="utf-8"))), a.months)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
