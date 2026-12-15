"""Decide, ad by ad, whether to cut, hold or scale.

Rules (all thresholds are set by your target CPA, so the same rules work for any account):
  TOO EARLY  under 1x target CPA spent, or live under 3 days: let it learn
  CUT        spent 2x target CPA with no purchase, or CPA above 1.5x target after 3x target CPA spent
  SCALE      CPA at or under target, ROAS at or over target, and 3+ purchases
  HOLD       everything else: keep watching

Input CSV columns: ad, days_live, spend, purchases, revenue

Usage:
    python kill_hold_scale.py sample_data/ads.csv --target-cpa 30 --target-roas 2.0
"""
import argparse
import json
import csv
import sys
from pathlib import Path


def decide(row, target_cpa, target_roas):
    spend, purchases, revenue = float(row["spend"]), int(float(row["purchases"])), float(row["revenue"])
    days = int(float(row.get("days_live", 99)))
    cpa = spend / purchases if purchases else None
    roas = revenue / spend if spend else 0
    if days < 3 or spend < target_cpa:
        return "TOO EARLY", f"${spend:.0f} spent over {days} days; needs at least ${target_cpa:.0f} and 3 days"
    if purchases == 0 and spend >= 2 * target_cpa:
        return "CUT", f"${spend:.0f} spent (2x+ target CPA) with no purchase"
    if cpa and cpa > 1.5 * target_cpa and spend >= 3 * target_cpa:
        return "CUT", f"CPA ${cpa:.0f} is {cpa / target_cpa:.1f}x target after ${spend:.0f}"
    if cpa and cpa <= target_cpa and roas >= target_roas and purchases >= 3:
        return "SCALE", f"CPA ${cpa:.0f}, ROAS {roas:.2f}, {purchases} purchases"
    detail = f"CPA ${cpa:.0f}" if cpa else "no purchase yet"
    return "HOLD", f"{detail}, ROAS {roas:.2f}; not enough evidence either way"


def run(rows, target_cpa, target_roas):
    order = {"CUT": 0, "SCALE": 1, "HOLD": 2, "TOO EARLY": 3}
    out = [{"ad": r["ad"], "spend": float(r["spend"]), **dict(zip(("decision", "why"), decide(r, target_cpa, target_roas)))}
           for r in rows]
    return sorted(out, key=lambda r: (order[r["decision"]], -r["spend"]))


def report(results, target_cpa, target_roas):
    counts = {d: sum(r["decision"] == d for r in results) for d in ("CUT", "SCALE", "HOLD", "TOO EARLY")}
    wasted = sum(r["spend"] for r in results if r["decision"] == "CUT")
    lines = ["# Kill, hold or scale", "", f"Target CPA ${target_cpa:.0f}, target ROAS {target_roas:.2f}. "
             + ", ".join(f"{v} {k.lower()}" for k, v in counts.items()) + f". Spend on ads to cut: ${wasted:,.0f}.", "",
             "| Decision | Ad | Spend | Why |", "| --- | --- | --- | --- |"]
    lines += [f"| {r['decision']} | {r['ad']} | ${r['spend']:,.0f} | {r['why']} |" for r in results]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("csv", type=Path)
    p.add_argument("--target-cpa", type=float, required=True)
    p.add_argument("--target-roas", type=float, default=2.0)
    a = p.parse_args(argv)
    rows = list(csv.DictReader(a.csv.open(newline="", encoding="utf-8")))
    result = run(rows, a.target_cpa, a.target_roas)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result, a.target_cpa, a.target_roas))
    return 0


if __name__ == "__main__":
    sys.exit(main())
