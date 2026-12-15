"""Generate 42 days of realistic sample data for a fictional DTC brand.

Writes one CSV per source into sample_data/, shaped like the exports you would
pull from Shopify, Meta Ads, Google Ads, GA4 and Klaviyo.

Usage:
    python generate_sample_data.py [--days 42] [--end 2027-01-31] [--seed 7]
"""
import argparse
import csv
import datetime as dt
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent / "sample_data"


def generate(days: int, end: dt.date, seed: int) -> dict[str, list[dict]]:
    rng = random.Random(seed)
    data = {k: [] for k in ("orders", "meta_ads", "google_ads", "ga4", "klaviyo")}
    for i in range(days):
        day = end - dt.timedelta(days=days - 1 - i)
        weekend = day.weekday() >= 5
        trend = 1 + i / days * 0.35                      # growing brand
        fatigue = 1 - max(0, i - days + 10) * 0.05       # Meta creative fatigue in the last 10 days
        noise = lambda s=0.08: rng.gauss(1, s)            # noqa: E731

        meta_spend = round(900 * trend * noise(0.05), 2)
        meta_clicks = int(meta_spend / 1.15 * fatigue * noise())
        meta_purch = max(1, int(meta_clicks * 0.028 * noise(0.12)))
        g_spend = round(420 * trend * noise(0.05), 2)
        g_clicks = int(g_spend / 0.95 * noise())
        g_conv = max(1, int(g_clicks * 0.035 * noise(0.12)))

        sessions = int((meta_clicks + g_clicks) * 1.9 * (0.85 if weekend else 1) * noise(0.05))
        atc = int(sessions * 0.085 * noise(0.06))
        checkouts = int(atc * 0.55 * noise(0.06))
        purchases = int(checkouts * (0.62 if i < days - 4 else 0.48) * noise(0.05))  # checkout issue in the last 4 days
        aov = 54 * noise(0.04)
        email_rev = round(purchases * aov * 0.22 * noise(0.15), 2)
        new_cust = int(purchases * 0.68 * noise(0.05))

        data["orders"].append({"date": day.isoformat(), "orders": purchases, "new_customers": new_cust,
                               "revenue": round(purchases * aov, 2)})
        data["meta_ads"].append({"date": day.isoformat(), "spend": meta_spend, "impressions": int(meta_spend * 62 * noise()),
                                 "clicks": meta_clicks, "purchases": meta_purch,
                                 "purchase_value": round(meta_purch * aov, 2)})
        data["google_ads"].append({"date": day.isoformat(), "spend": g_spend, "clicks": g_clicks, "conversions": g_conv,
                                   "conversion_value": round(g_conv * aov, 2)})
        data["ga4"].append({"date": day.isoformat(), "sessions": sessions, "add_to_carts": atc,
                            "checkouts": checkouts, "purchases": purchases})
        data["klaviyo"].append({"date": day.isoformat(), "emails_sent": int(4000 * noise(0.3)) if not weekend else 0,
                                "email_revenue": email_rev,
                                "new_subscribers": int(40 * trend * (1 + 0.3 * math.sin(i)) * noise(0.1))})
    return data


def write(data: dict[str, list[dict]], out: Path = OUT) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in data.items():
        with (out / f"{name}.csv").open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--days", type=int, default=42)
    p.add_argument("--end", type=dt.date.fromisoformat, default=dt.date(2027, 1, 31))
    p.add_argument("--seed", type=int, default=7)
    a = p.parse_args()
    write(generate(a.days, a.end, a.seed))
    print(f"Wrote {a.days} days of sample data to {OUT}")
