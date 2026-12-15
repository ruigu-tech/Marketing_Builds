"""Which formats, angles and creators actually sell? Read it from your ad names.

If your team names ads with a convention (for example FORMAT_angle_creator_version),
this splits every name into its parts and adds up spend, CTR, CPA and ROAS for each
format, angle and creator. Ads that break the convention are listed so you can fix them.

Input CSV columns: ad_name, spend, impressions, clicks, purchases, revenue

Usage:
    python creative_analysis.py sample_data/ads.csv --pattern format_angle_creator_version --min-spend 300
"""
import argparse
import json
import csv
import sys
from collections import defaultdict
from pathlib import Path


def parse(name, fields, sep="_"):
    parts = name.split(sep)
    if len(parts) != len(fields):
        return None
    return dict(zip(fields, parts))


def analyse(rows, fields, sep="_", min_spend=0):
    groups = {f: defaultdict(lambda: defaultdict(float)) for f in fields}
    unparsed = []
    for r in rows:
        parsed = parse(r["ad_name"], fields, sep)
        if not parsed:
            unparsed.append(r["ad_name"])
            continue
        for f in fields:
            g = groups[f][parsed[f].lower()]
            for k in ("spend", "impressions", "clicks", "purchases", "revenue"):
                g[k] += float(r[k] or 0)
            g["ads"] += 1
    tables = {}
    for f, vals in groups.items():
        rows_out = []
        for value, g in vals.items():
            if g["spend"] < min_spend:
                continue
            rows_out.append({
                "value": value, "ads": int(g["ads"]), "spend": g["spend"],
                "ctr": g["clicks"] / g["impressions"] if g["impressions"] else 0,
                "cpa": g["spend"] / g["purchases"] if g["purchases"] else None,
                "roas": g["revenue"] / g["spend"] if g["spend"] else 0,
            })
        tables[f] = sorted(rows_out, key=lambda x: -x["roas"])
    return tables, unparsed


def report(tables, unparsed, skip=("version",)):
    lines = ["# Creative analysis by attribute", ""]
    for f, rows in tables.items():
        if f in skip:
            continue
        lines += [f"## By {f}", "", "| " + f.title() + " | Ads | Spend | CTR | CPA | ROAS |", "| --- | --- | --- | --- | --- | --- |"]
        for r in rows:
            cpa = f"${r['cpa']:,.0f}" if r["cpa"] else "no sales"
            lines.append(f"| {r['value']} | {r['ads']} | ${r['spend']:,.0f} | {r['ctr']:.2%} | {cpa} | {r['roas']:.2f} |")
        if rows:
            best, worst = rows[0], rows[-1]
            if best is not worst:
                lines += ["", f"Best {f}: **{best['value']}** (ROAS {best['roas']:.2f}). Weakest: {worst['value']} (ROAS {worst['roas']:.2f})."]
        lines.append("")
    if unparsed:
        lines += [f"## {len(unparsed)} ad names break the naming convention", ""] + [f"- {n}" for n in unparsed]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("csv", type=Path)
    p.add_argument("--pattern", default="format_angle_creator_version", help="Name parts in order, joined by the separator")
    p.add_argument("--sep", default="_")
    p.add_argument("--min-spend", type=float, default=0)
    a = p.parse_args(argv)
    fields = a.pattern.split("_") if a.sep == "_" else a.pattern.split(a.sep)
    rows = list(csv.DictReader(a.csv.open(newline="", encoding="utf-8")))
    tables, unparsed = analyse(rows, fields, a.sep, a.min_spend)
    result = {"tables": tables, "unparsed": unparsed}
    print(json.dumps(result, indent=2, default=str) if a.json else report(tables, unparsed))
    return 0


if __name__ == "__main__":
    sys.exit(main())
