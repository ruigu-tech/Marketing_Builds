"""Work backwards from a profit goal to the ad numbers you need.

Given revenue, gross margin, fixed costs and a profit target, it gives the
maximum ad spend, the MER (revenue per $1 of ads) you must hold, and the
maximum cost per new customer, so the media team has targets that tie to profit.

Usage:
    python mer_plan.py --revenue 150000 --margin 0.62 --fixed 38000 --profit-target 15000 --aov 54 --new-share 0.6
"""
import argparse
import json
import sys


def plan(revenue, margin, fixed, profit_target, aov, new_share):
    gross_profit = revenue * margin
    max_spend = gross_profit - fixed - profit_target
    if max_spend <= 0:
        return {"ok": False, "gross_profit": gross_profit, "shortfall": -max_spend}
    breakeven_spend = gross_profit - fixed
    orders = revenue / aov
    new_customers = orders * new_share
    return {
        "ok": True, "gross_profit": gross_profit, "max_spend": max_spend,
        "required_mer": revenue / max_spend, "breakeven_mer": revenue / breakeven_spend,
        "orders": orders, "new_customers": new_customers, "max_cac": max_spend / new_customers,
        "spend_share": max_spend / revenue,
    }


def report(p, a):
    if not p["ok"]:
        return (f"# MER plan\n\nAt ${a.revenue:,.0f} revenue and {a.margin:.0%} margin, gross profit is ${p['gross_profit']:,.0f}. "
                f"That does not cover fixed costs and the profit target, even with zero ad spend (short by ${p['shortfall']:,.0f}). "
                "Raise revenue or margin, or lower the target.\n")
    return "\n".join([
        "# MER plan", "",
        f"To make ${a.profit_target:,.0f} profit on ${a.revenue:,.0f} revenue ({a.margin:.0%} gross margin, ${a.fixed:,.0f} fixed costs):", "",
        "| Target | Value |", "| --- | --- |",
        f"| Maximum ad spend | ${p['max_spend']:,.0f} ({p['spend_share']:.0%} of revenue) |",
        f"| MER to hold | {p['required_mer']:.2f} or better |",
        f"| MER where profit hits zero | {p['breakeven_mer']:.2f} |",
        f"| Maximum cost per new customer | ${p['max_cac']:,.2f} ({p['new_customers']:,.0f} new customers from {p['orders']:,.0f} orders) |",
        "", "Give the media team the MER and CAC lines, not just a budget: they tie every day's results to the profit goal.",
    ]) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("--revenue", type=float, required=True, help="Revenue for the period")
    p.add_argument("--margin", type=float, required=True, help="Gross margin after product, shipping and fees, 0 to 1")
    p.add_argument("--fixed", type=float, required=True, help="Fixed costs for the period (team, tools, rent)")
    p.add_argument("--profit-target", type=float, default=0)
    p.add_argument("--aov", type=float, required=True, help="Average order value")
    p.add_argument("--new-share", type=float, default=0.6, help="Share of orders from new customers")
    a = p.parse_args(argv)
    result = plan(a.revenue, a.margin, a.fixed, a.profit_target, a.aov, a.new_share)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result, a))
    return 0


if __name__ == "__main__":
    sys.exit(main())
