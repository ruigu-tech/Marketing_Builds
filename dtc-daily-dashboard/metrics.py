"""Load the source CSVs, compute daily KPIs and generate 'what to do next' actions."""
import csv
from pathlib import Path

SOURCES = ("orders", "meta_ads", "google_ads", "ga4", "klaviyo")

DEFAULT_TARGETS = {
    "mer": 2.0,               # revenue / total paid spend
    "cac_rise_pct": 20,       # flag if CAC rises more than this, week on week
    "cvr_drop_pct": 15,       # flag if site conversion falls more than this
    "checkout_rate": 0.55,    # purchases / checkouts below this = checkout problem
    "email_share": 0.20,      # email revenue / total revenue
    "ctr_drop_pct": 15,       # Meta click-through drop = creative fatigue
}


def _num(v: str) -> float:
    try:
        return float(v)
    except (TypeError, ValueError):
        return 0.0


def load(folder: Path) -> list[dict]:
    """Join every source by date into one row per day."""
    days: dict[str, dict] = {}
    for src in SOURCES:
        path = folder / f"{src}.csv"
        if not path.exists():
            raise FileNotFoundError(f"Missing {path}. Each source needs a CSV with a 'date' column.")
        with path.open(newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                d = days.setdefault(row["date"], {"date": row["date"]})
                for k, v in row.items():
                    if k != "date":
                        d[f"{src}.{k}"] = _num(v)
    return [days[k] for k in sorted(days)]


def _div(a: float, b: float) -> float:
    return a / b if b else 0.0


def daily_kpis(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        spend = r.get("meta_ads.spend", 0) + r.get("google_ads.spend", 0)
        revenue = r.get("orders.revenue", 0)
        out.append({
            "date": r["date"],
            "revenue": round(revenue, 2),
            "orders": int(r.get("orders.orders", 0)),
            "new_customers": int(r.get("orders.new_customers", 0)),
            "spend": round(spend, 2),
            "meta_spend": round(r.get("meta_ads.spend", 0), 2),
            "google_spend": round(r.get("google_ads.spend", 0), 2),
            "mer": round(_div(revenue, spend), 2),
            "cac": round(_div(spend, r.get("orders.new_customers", 0)), 2),
            "aov": round(_div(revenue, r.get("orders.orders", 0)), 2),
            "sessions": int(r.get("ga4.sessions", 0)),
            "add_to_carts": int(r.get("ga4.add_to_carts", 0)),
            "checkouts": int(r.get("ga4.checkouts", 0)),
            "purchases": int(r.get("ga4.purchases", 0)),
            "cvr": round(_div(r.get("ga4.purchases", 0), r.get("ga4.sessions", 0)), 4),
            "meta_ctr": round(_div(r.get("meta_ads.clicks", 0), r.get("meta_ads.impressions", 0)), 4),
            "email_revenue": round(r.get("klaviyo.email_revenue", 0), 2),
            "new_subscribers": int(r.get("klaviyo.new_subscribers", 0)),
        })
    return out


def window(kpis: list[dict], days: int, offset: int = 0) -> dict:
    """Totals and ratios for a window of `days`, ending `offset` days before the last day."""
    end = len(kpis) - offset
    rows = kpis[max(0, end - days):end]
    s = lambda k: sum(r[k] for r in rows)  # noqa: E731
    impressions_ctr = [r["meta_ctr"] for r in rows if r["meta_ctr"]]
    return {
        "days": len(rows),
        "start": rows[0]["date"] if rows else None,
        "end": rows[-1]["date"] if rows else None,
        "revenue": round(s("revenue"), 2),
        "orders": int(s("orders")),
        "spend": round(s("spend"), 2),
        "mer": round(_div(s("revenue"), s("spend")), 2),
        "new_customers": int(s("new_customers")),
        "cac": round(_div(s("spend"), s("new_customers")), 2),
        "aov": round(_div(s("revenue"), s("orders")), 2),
        "cvr": round(_div(s("purchases"), s("sessions")), 4),
        "checkout_rate": round(_div(s("purchases"), s("checkouts")), 4),
        "email_share": round(_div(s("email_revenue"), s("revenue")), 4),
        "meta_ctr": round(sum(impressions_ctr) / len(impressions_ctr), 4) if impressions_ctr else 0,
        "sessions": int(s("sessions")), "add_to_carts": int(s("add_to_carts")),
        "checkouts": int(s("checkouts")), "purchases": int(s("purchases")),
    }


def pct_change(new: float, old: float) -> float:
    return round((new - old) / old * 100, 1) if old else 0.0


def next_actions(this_week: dict, last_week: dict, targets: dict = DEFAULT_TARGETS) -> list[dict]:
    """Plain rules that turn the numbers into a short to-do list, most urgent first."""
    actions = []
    if this_week["checkout_rate"] < targets["checkout_rate"]:
        actions.append({"priority": 1, "area": "Website", "title": "Check the checkout",
                        "why": f"Only {this_week['checkout_rate']:.0%} of checkouts became orders this week "
                               f"(target {targets['checkout_rate']:.0%}, last week {last_week['checkout_rate']:.0%}). "
                               "Test payment methods, shipping costs and discount codes on mobile."})
    ctr_change = pct_change(this_week["meta_ctr"], last_week["meta_ctr"])
    if ctr_change <= -targets["ctr_drop_pct"]:
        actions.append({"priority": 2, "area": "Paid social", "title": "Refresh Meta creative",
                        "why": f"Meta click-through fell {abs(ctr_change)}% week on week: the ads are tiring. "
                               "Launch two or three new hooks on the best-selling angle."})
    cac_change = pct_change(this_week["cac"], last_week["cac"])
    if cac_change >= targets["cac_rise_pct"]:
        actions.append({"priority": 2, "area": "Paid media", "title": "Find what is driving CAC up",
                        "why": f"Cost per new customer rose {cac_change}% to ${this_week['cac']:.0f}. "
                               "Split it by channel before raising budgets."})
    if this_week["mer"] < targets["mer"]:
        actions.append({"priority": 2, "area": "Budget", "title": "Hold spend increases",
                        "why": f"Every $1 of ads returned ${this_week['mer']:.2f} in revenue (target ${targets['mer']:.2f})."})
    cvr_change = pct_change(this_week["cvr"], last_week["cvr"])
    if cvr_change <= -targets["cvr_drop_pct"]:
        actions.append({"priority": 3, "area": "Website", "title": "Review landing pages",
                        "why": f"Site conversion fell {abs(cvr_change)}% week on week to {this_week['cvr']:.2%}."})
    if this_week["email_share"] < targets["email_share"]:
        actions.append({"priority": 3, "area": "Email", "title": "Grow email revenue",
                        "why": f"Email drove {this_week['email_share']:.0%} of revenue (target {targets['email_share']:.0%}). "
                               "Check the abandoned checkout and post-purchase flows are live."})
    if not actions:
        actions.append({"priority": 3, "area": "All", "title": "No alerts",
                        "why": "Every number is inside its target. Keep testing one new idea a week."})
    return sorted(actions, key=lambda a: a["priority"])
