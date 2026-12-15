"""Audit a Klaviyo account's flows against a core-flow checklist.

Input: a JSON export of flows (see sample_data/klaviyo_flows.json for the shape).
Output: a scored Markdown report with the fixes in priority order.

Usage:
    python klaviyo_audit.py sample_data/klaviyo_flows.json --out klaviyo-audit.md
"""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_flow(item: dict, flows: list[dict]) -> dict | None:
    for flow in flows:
        text = f"{flow.get('name', '')} {flow.get('trigger', '')}".lower()
        if any(word in text for word in item["match"]):
            return flow
    return None


def audit(export: dict, checklist: list[dict]) -> dict:
    results, score, total = [], 0.0, 0
    for item in checklist:
        total += item["weight"]
        flow = find_flow(item, export.get("flows", []))
        if flow is None:
            status, earned, fix = "missing", 0, f"Build the {item['name'].lower()} flow ({item['min_messages']}+ messages)."
        else:
            n = len(flow.get("messages", []))
            live = flow.get("status", "").lower() == "live"
            if not live:
                status, earned = flow.get("status", "off"), item["weight"] * 0.25
                fix = f"Turn on '{flow['name']}' (it is {flow.get('status', 'off')})"
                fix += f" and add {item['min_messages'] - n} more message(s)." if n < item["min_messages"] else "."
            elif n < item["min_messages"]:
                status, earned = "thin", item["weight"] * 0.6
                fix = f"Add {item['min_messages'] - n} more message(s) to '{flow['name']}' (has {n})."
            else:
                status, earned, fix = "ok", item["weight"], ""
        score += earned
        results.append({**item, "status": status, "earned": round(earned, 1), "flow": flow, "fix": fix})
    # Biggest points lost first: that is roughly where the most revenue is being left behind.
    fixes = sorted([r for r in results if r["fix"]], key=lambda r: -(r["weight"] - r["earned"]))
    return {"account": export.get("account", "Account"), "score": round(score / total * 100), "results": results, "fixes": fixes}


def to_markdown(report: dict) -> str:
    out = [f"# Klaviyo flow audit: {report['account']}", "",
           f"**Score: {report['score']} / 100** (core flows present, live and complete, weighted by revenue impact)", "",
           "## Fix first", ""]
    if not report["fixes"]:
        out.append("Nothing to fix: every core flow is live and complete.")
    for i, r in enumerate(report["fixes"], 1):
        out.append(f"{i}. **{r['fix']}** {r['why']}")
    out += ["", "## Every core flow", "", "| Flow | Status | Messages | Revenue, last 30 days | Points |", "| --- | --- | --- | --- | --- |"]
    for r in report["results"]:
        f = r["flow"] or {}
        msgs = len(f.get("messages", [])) if f else 0
        rev = f.get("last_30d", {}).get("revenue")
        rev_txt = f"${rev:,.0f}" if rev is not None else "n/a"
        out.append(f"| {r['name']} | {r['status']} | {msgs} (min {r['min_messages']}) | {rev_txt} | {r['earned']} / {r['weight']} |")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("export", type=Path)
    p.add_argument("--checklist", type=Path, default=HERE / "checklists" / "klaviyo_flows.json")
    p.add_argument("--out", type=Path)
    a = p.parse_args(argv)
    report = audit(json.loads(a.export.read_text(encoding="utf-8")), json.loads(a.checklist.read_text(encoding="utf-8")))
    if a.json:
        print(json.dumps(report, indent=2, default=str))
        return 0
    md = to_markdown(report)
    if a.out:
        a.out.write_text(md, encoding="utf-8")
        print(f"Score {report['score']}/100. Report written to {a.out}")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
