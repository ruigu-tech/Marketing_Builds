# DTC Daily Dashboard

One page that shows how an online brand did this week across every channel, and what to fix first.

![Dashboard built from the sample data](docs/screenshot.png)

## The problem

A direct-to-consumer brand's numbers live in five places: Shopify for orders, Meta Ads and Google Ads for spend, GA4 for the site, Klaviyo for email. Each morning someone opens all five, copies numbers into a sheet and tries to work out why sales dipped. By the time the report is done, the day is half gone, and the report says what happened but not what to do.

## Who it's for

Founders, marketing leads and agency account managers running a DTC brand on paid social, search and email.

## What it does

- Joins the five sources by day and works out revenue, orders, ad spend, **MER** (revenue for each $1 of ads), **CAC** (ad spend per new customer), site conversion, checkout completion and email's share of revenue.
- Compares this week with last week.
- Turns the numbers into a short **"what to do next"** list using plain rules: checkout completion below target, Meta click-through falling (creative fatigue), CAC rising, MER below target, conversion dropping, email under-earning.
- Writes one self-contained HTML file: no server, no login. Charts have hover tooltips and a table view, and dark mode follows the reader's system setting.

## Result

On the sample data, it flags a checkout problem as the top priority: completion fell from 62% to 53% while traffic fell only 8%. A person scanning the revenue chart would likely blame the ads instead. Producing the page takes under a second, so the morning numbers are ready before anyone opens Ads Manager.

## How to run it

Requires Python 3.9+ and no other packages.

```bash
python generate_sample_data.py          # 42 days of fictional data in sample_data/
python build_dashboard.py --out dashboard.html
open dashboard.html                     # or double-click it

python -m unittest discover tests
```

## Use your own data

Export each source as a CSV, one row per day, with these columns, and point `--data` at the folder:

| File | Columns |
| --- | --- |
| `orders.csv` (Shopify) | date, orders, new_customers, revenue |
| `meta_ads.csv` | date, spend, impressions, clicks, purchases, purchase_value |
| `google_ads.csv` | date, spend, clicks, conversions, conversion_value |
| `ga4.csv` | date, sessions, add_to_carts, checkouts, purchases |
| `klaviyo.csv` | date, emails_sent, email_revenue, new_subscribers |

```bash
python build_dashboard.py --data my_exports --brand "My Brand" --target-mer 2.5 --out dashboard.html
```

Thresholds for each alert live in `DEFAULT_TARGETS` in `metrics.py`. To refresh it daily, schedule the export and the build with cron, a GitHub Action, or an AI agent that pulls the data through connectors such as Windsor.ai.
