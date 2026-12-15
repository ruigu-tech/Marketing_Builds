"""Persona-first market sizing: TAM, SAM per persona, SOM at 1%, 3% and 5%.

TAM is the whole category. Each persona's SAM is TAM narrowed by a written chain
of filters (each one a share with a source), so every number can be challenged.
SOM is shown at 1/3/5% of each SAM, valued at three lifetime-value tiers, and
checked against your real customer count if you give it.

Input: a JSON file like sample_data/coffee_subscription.json

Usage:
    python market_size.py sample_data/coffee_subscription.json
"""
import argparse
import json
import sys
from pathlib import Path

SOM_SHARES = (0.01, 0.03, 0.05)


def size(model):
    tam_people = model["tam"]["people"]
    tam_value = tam_people * model["tam"]["annual_spend_per_person"]
    personas = []
    for p in model["personas"]:
        people, steps = tam_people, []
        for f in p["filters"]:
            people *= f["share"]
            steps.append({**f, "people_after": people})
        som = {s: {t["name"]: people * s * t["ltv"] for t in model["ltv_tiers"]} for s in SOM_SHARES}
        personas.append({"name": p["name"], "sam_people": people, "steps": steps,
                         "som_customers": {s: people * s for s in SOM_SHARES}, "som_value": som})
    sam_total = sum(p["sam_people"] for p in personas)
    check = None
    if model.get("actual_customers"):
        implied = model["actual_customers"] / sam_total
        check = {"actual": model["actual_customers"], "share_of_sam": implied,
                 "note": "below the 1% case: SOM targets are a stretch" if implied < 0.01 else "inside the SOM range: the model looks grounded"}
    return {"name": model["name"], "tam_people": tam_people, "tam_value": tam_value, "personas": personas,
            "sam_total": sam_total, "tiers": model["ltv_tiers"], "check": check, "source": model["tam"].get("source", "")}


def report(r):
    lines = [f"# Market size: {r['name']}", "",
             f"**TAM:** {r['tam_people']:,.0f} people, ${r['tam_value'] / 1e9:,.2f}bn a year. Source: {r['source']}", ""]
    for p in r["personas"]:
        lines += [f"## {p['name']}", "", "| Filter | Share | People left | Source |", "| --- | --- | --- | --- |"]
        for s in p["steps"]:
            lines.append(f"| {s['label']} | {s['share']:.0%} | {s['people_after']:,.0f} | {s.get('source', '')} |")
        lines += ["", f"**SAM: {p['sam_people']:,.0f} people.**", "",
                  "| SOM | Customers | " + " | ".join(f"Value at {t['name']} LTV (${t['ltv']:,.0f})" for t in r["tiers"]) + " |",
                  "| --- | --- | " + "--- | " * len(r["tiers"])]
        for s in SOM_SHARES:
            vals = " | ".join(f"${p['som_value'][s][t['name']] / 1e6:,.2f}m" for t in r["tiers"])
            lines.append(f"| {s:.0%} | {p['som_customers'][s]:,.0f} | {vals} |")
        lines.append("")
    lines.append(f"**Total SAM across personas:** {r['sam_total']:,.0f} people.")
    if r["check"]:
        c = r["check"]
        lines += ["", f"**Calibration:** today's {c['actual']:,} customers are {c['share_of_sam']:.2%} of SAM, {c['note']}."]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("model", type=Path)
    a = p.parse_args(argv)
    result = size(json.loads(a.model.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
