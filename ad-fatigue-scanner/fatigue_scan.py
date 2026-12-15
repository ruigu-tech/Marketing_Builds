"""Find ads that are wearing out, before they waste a week of budget.

Compares each ad's last 7 days with the 7 days before, on four signals:
  - CTR decay         click-through rate down 20% or more
  - Frequency creep   frequency up 25% or more, or above 3.0
  - CPC inflation     cost per click up 25% or more
  - Hook rate decay   3-second video views per impression down 20% or more (video only)
An ad with two or more signals is flagged. Signals are shown, not blended into a score:
you decide whether to pause, refresh or leave it.

Input CSV columns: date, ad, impressions, reach, clicks, spend, video_3s_views (blank for statics)

Usage:
    python fatigue_scan.py sample_data/ads_daily.csv [--today 2027-01-31]
    python fatigue_scan.py --make-sample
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
THRESHOLDS = {"ctr_drop": 0.20, "freq_rise": 0.25, "freq_max": 3.0, "cpc_rise": 0.25, "hook_drop": 0.20}


def _f(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def totals(rows):
    s = lambda k: sum(_f(r.get(k)) or 0 for r in rows)  # noqa: E731
    imp, reach, clicks, spend = s("impressions"), s("reach"), s("clicks"), s("spend")
    v3 = [_f(r.get("video_3s_views")) for r in rows]
    is_video = any(v is not None for v in v3)
    return {
        "impressions": imp, "spend": spend,
        "ctr": clicks / imp if imp else 0,
        "freq": imp / reach if reach else 0,
        "cpc": spend / clicks if clicks else 0,
        "hook": (sum(v or 0 for v in v3) / imp if imp else 0) if is_video else None,
    }


def change(new, old):
    return (new - old) / old if old else 0.0


def scan(rows, today, t=THRESHOLDS):
    by_ad = defaultdict(list)
    for r in rows:
        by_ad[r["ad"]].append(r)
    recent_start, prior_start = today - dt.timedelta(days=6), today - dt.timedelta(days=13)
    results = []
    for ad, ad_rows in by_ad.items():
        dated = [(dt.date.fromisoformat(r["date"]), r) for r in ad_rows]
        recent = [r for d, r in dated if recent_start <= d <= today]
        prior = [r for d, r in dated if prior_start <= d < recent_start]
        if not recent or not prior:
            continue
        a, b = totals(recent), totals(prior)
        signals = []
        c = change(a["ctr"], b["ctr"])
        if c <= -t["ctr_drop"]:
            signals.append(f"CTR {c:+.0%} ({b['ctr']:.2%} to {a['ctr']:.2%})")
        f = change(a["freq"], b["freq"])
        if f >= t["freq_rise"] or a["freq"] >= t["freq_max"]:
            signals.append(f"Frequency {b['freq']:.1f} to {a['freq']:.1f}")
        p = change(a["cpc"], b["cpc"])
        if p >= t["cpc_rise"]:
            signals.append(f"CPC {p:+.0%} (${b['cpc']:.2f} to ${a['cpc']:.2f})")
        if a["hook"] is not None and b["hook"]:
            h = change(a["hook"], b["hook"])
            if h <= -t["hook_drop"]:
                signals.append(f"Hook rate {h:+.0%} ({b['hook']:.0%} to {a['hook']:.0%})")
        results.append({"ad": ad, "spend_7d": round(a["spend"], 2), "signals": signals, "flagged": len(signals) >= 2})
    return sorted(results, key=lambda r: (-len(r["signals"]), -r["spend_7d"]))


def report(results):
    flagged = [r for r in results if r["flagged"]]
    lines = [f"# Ad fatigue scan", "", f"{len(flagged)} of {len(results)} ads show two or more fatigue signals.", "",
             "| Ad | Spend, last 7 days | Signals |", "| --- | --- | --- |"]
    for r in results:
        mark = "**" if r["flagged"] else ""
        lines.append(f"| {mark}{r['ad']}{mark} | ${r['spend_7d']:,.0f} | {'; '.join(r['signals']) or 'none'} |")
    lines += ["", "Flagged ads: refresh the hook or swap the creative before cutting the ad set."]
    return "\n".join(lines) + "\n"


def make_sample(path=HERE / "sample_data" / "ads_daily.csv", end=dt.date(2027, 1, 31)):
    rng = random.Random(3)
    ads = {"VID_morning-ritual_Nate": (True, 0.035), "VID_price-per-cup_Bella": (True, 0.0),
           "IMG_bag-closeup": (False, 0.03), "IMG_customer-quote": (False, 0.0), "VID_unboxing_Ryan": (True, 0.0)}
    rows = []
    for ad, (video, decay) in ads.items():
        for i in range(14):
            d = end - dt.timedelta(days=13 - i)
            wear = 1 - decay * i
            imp = int(rng.uniform(9000, 11000) * (1 + decay * i * 0.5))
            reach = int(imp / (1.4 + (decay * i * 2.2)))
            clicks = int(imp * 0.014 * wear * rng.uniform(0.92, 1.08))
            spend = round(imp / 1000 * 11 * (1 + decay * i * 0.6), 2)
            v3 = int(imp * 0.32 * wear) if video else ""
            rows.append({"date": d.isoformat(), "ad": ad, "impressions": imp, "reach": reach, "clicks": clicks,
                         "spend": spend, "video_3s_views": v3})
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return path


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("csv", nargs="?", type=Path)
    p.add_argument("--today", type=dt.date.fromisoformat)
    p.add_argument("--make-sample", action="store_true")
    a = p.parse_args(argv)
    if a.make_sample:
        print(f"Wrote {make_sample()}")
        return 0
    if not a.csv:
        p.error("give a CSV, or --make-sample")
    rows = list(csv.DictReader(a.csv.open(newline="", encoding="utf-8")))
    today = a.today or max(dt.date.fromisoformat(r["date"]) for r in rows)
    result = scan(rows, today)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
