"""Turn a finished engagement into a benchmark card the next team can beat.

Most engagements end with a goodbye call and a folder nobody opens. This
writes a one-page card from a small JSON file: the metric moves (start, end,
change, days taken), how much of the plan shipped, a team score on Google's
five Project Aristotle dynamics, and an after-action review (what was meant to
happen, what happened, why, what to keep or change). Run the same card at the
end of the next engagement and the two are directly comparable.

Usage:
    python case_study.py sample_data/engagement.json > case-study.md
"""
import argparse
import json
import sys
from pathlib import Path

DYNAMICS = ["psychological_safety", "dependability", "structure_and_clarity", "meaning", "impact"]


def card(e):
    metrics = []
    for m in e["metrics"]:
        start, end = m["start"], m["end"]
        change = (end - start) / start if start else 0
        improved = (end < start) if m.get("better") == "down" else (end > start)
        mult = (start / end if m.get("better") == "down" else end / start) if start and end else None
        metrics.append({**m, "change": change, "improved": improved, "multiple": mult})
    d = e["deliverables"]
    team = e.get("team_scores", {})
    composite = sum(team.get(k, 0) for k in DYNAMICS) / len(DYNAMICS) if team else None
    weakest = min(DYNAMICS, key=lambda k: team.get(k, 5)) if team else None
    return {"e": e, "metrics": metrics, "shipped": d["complete"] / d["total"], "partial": d.get("partial", 0),
            "composite": composite, "weakest": weakest, "team": team}


def fmt(v, unit):
    if unit == "$":
        return f"${v:,.0f}"
    if unit == "%":
        return f"{v:.2f}%"
    return f"{v:,.0f}{(' ' + unit) if unit else ''}"


def report(c):
    e = c["e"]
    lines = [f"# {e['name']}: benchmark card", "",
             f"{e['summary']}", "",
             f"**Window:** {e['start']} to {e['end']} ({e['days']} days) · **Team:** {e['team_size']} people · **Outcome:** {e['outcome']}", "",
             "## The bar this engagement set", "", "| Metric | Start | End | Change | Days |", "| --- | --- | --- | --- | --- |"]
    for m in c["metrics"]:
        mult = f" ({m['multiple']:.0f}x)" if m["multiple"] and m["multiple"] >= 3 else ""
        lines.append(f"| {m['name']} | {fmt(m['start'], m.get('unit', ''))} | {fmt(m['end'], m.get('unit', ''))} | "
                     f"{m['change']:+.0%}{mult}{'' if m['improved'] else ' (worse)'} | {m.get('days', '')} |")
    d = e["deliverables"]
    lines += ["", f"**Deliverables:** {d['complete']} of {d['total']} complete ({c['shipped']:.0%}), {c['partial']} partial."]
    if c["team"]:
        lines += ["", "## Team (Project Aristotle dynamics, 1 to 5)", "", "| Dynamic | Score |", "| --- | --- |"]
        lines += [f"| {k.replace('_', ' ').capitalize()} | {c['team'].get(k, '')} |" for k in DYNAMICS]
        lines += ["", f"Composite **{c['composite']:.1f} / 5**. Weakest: **{c['weakest'].replace('_', ' ')}**, fix this first next time."]
    if e.get("aar"):
        lines += ["", "## After-action review", "", "| Area | Meant to happen | Happened | Why | Keep or change |", "| --- | --- | --- | --- | --- |"]
        lines += [f"| {a['area']} | {a['planned']} | {a['actual']} | {a['why']} | {a['next']} |" for a in e["aar"]]
    if e.get("rules"):
        lines += ["", "## Rules for the next engagement", ""] + [f"{i}. {r}" for i, r in enumerate(e["rules"], 1)]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("engagement", type=Path)
    a = p.parse_args(argv)
    result = card(json.loads(a.engagement.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
