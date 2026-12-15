"""Will this offer make money? First-order loss, LTV, maximum CAC and payback.

Works out what one customer is worth under an offer, how much you can pay to
acquire them, which order pays back the acquisition cost, and the written
break-even condition: the repeat rate below which the offer loses money.

Usage:
    python offer_calc.py --price 36 --cogs 11 --shipping 6 --fees 0.03 --first-discount 1.0 --gifts 9 --retention 0.62 --cac 33
    python offer_calc.py --price 36 --cogs 11 --shipping 6 --retention 0.7 --cac 40 --horizon 12
"""
import argparse
import json
import sys


def contribution(price, cogs, shipping, fees, discount=0.0, gifts=0.0):
    paid = price * (1 - discount)
    return paid - cogs - shipping - gifts - paid * fees


def economics(price, cogs, shipping, fees, retention, cac, first_discount=0.0, gifts=0.0, horizon=12):
    first = contribution(price, cogs, shipping, fees, first_discount, gifts)
    repeat = contribution(price, cogs, shipping, fees)
    expected, cum, payback, alive = [], 0.0, None, 1.0
    for n in range(1, horizon + 1):
        cum += alive * (first if n == 1 else repeat)
        expected.append({"order": n, "still_subscribed": alive, "cumulative_contribution": cum})
        if payback is None and cum >= cac:
            payback = n
        alive *= retention
    ltv = cum
    # Break-even retention: smallest r with first + repeat * (r + r^2 + ... + r^(h-1)) >= cac
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        val = first + repeat * sum(mid ** k for k in range(1, horizon))
        lo, hi = (mid, hi) if val < cac else (lo, mid)
    breakeven_retention = hi if first + repeat * (horizon - 1) >= cac else None
    return {"first_order": first, "repeat_order": repeat, "ltv": ltv, "max_cac": ltv, "cac": cac,
            "profit_per_customer": ltv - cac, "payback_order": payback,
            "breakeven_retention": breakeven_retention, "retention": retention, "horizon": horizon, "curve": expected}


def money(v):
    return f"-${abs(v):,.2f}" if v < 0 else f"${v:,.2f}"


def report(e):
    lines = ["# Offer economics", "",
             f"- First order contribution: **{money(e['first_order'])}**" + (" (a loss, by design?)" if e["first_order"] < 0 else ""),
             f"- Each repeat order: **{money(e['repeat_order'])}**",
             f"- Lifetime contribution per customer ({e['horizon']} orders, {e['retention']:.0%} retention per order): **{money(e['ltv'])}**",
             f"- Most you can pay to acquire a customer and break even: **{money(e['max_cac'])}** (you pay ${e['cac']:,.2f})",
             f"- Profit per customer: **{money(e['profit_per_customer'])}**",
             f"- Payback: " + (f"**order {e['payback_order']}**" if e["payback_order"] else "**never** within the horizon"), ""]
    if e["breakeven_retention"] is not None:
        lines += ["## Break-even condition", "",
                  f"This offer loses money if fewer than **{e['breakeven_retention']:.0%}** of customers place each next order. "
                  f"Today's assumption is {e['retention']:.0%}. Write this number down, give it an owner, and check it weekly "
                  "(subscription-churn-monitor does this).", ""]
    lines += ["| Order | Customers still buying | Cumulative contribution |", "| --- | --- | --- |"]
    for c in e["curve"]:
        mark = " (pays back)" if c["order"] == e["payback_order"] else ""
        lines.append(f"| {c['order']} | {c['still_subscribed']:.0%} | {money(c['cumulative_contribution'])}{mark} |")
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("--price", type=float, required=True)
    p.add_argument("--cogs", type=float, required=True, help="Product cost per order")
    p.add_argument("--shipping", type=float, default=0)
    p.add_argument("--fees", type=float, default=0.03, help="Payment fees as a share of price")
    p.add_argument("--first-discount", type=float, default=0, help="First order discount, 0 to 1 (1 = free)")
    p.add_argument("--gifts", type=float, default=0, help="Cost of free gifts on the first order")
    p.add_argument("--retention", type=float, required=True, help="Share of customers who place each next order")
    p.add_argument("--cac", type=float, required=True)
    p.add_argument("--horizon", type=int, default=12, help="Orders to count")
    a = p.parse_args(argv)
    result = economics(a.price, a.cogs, a.shipping, a.fees, a.retention, a.cac, a.first_discount, a.gifts, a.horizon)
    print(json.dumps(result, indent=2, default=str) if a.json else report(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
