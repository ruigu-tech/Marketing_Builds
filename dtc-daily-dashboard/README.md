# dtc-daily-dashboard

One page that shows how an online brand did this week across every channel, and what to fix first.

![Dashboard built from the sample data](docs/screenshot.png)

A direct-to-consumer brand's numbers live in five places: Shopify for orders, Meta Ads and Google Ads for spend, GA4 for the site, Klaviyo for email. Each morning someone opens all five, copies numbers into a sheet and tries to work out why sales dipped. By the time the sheet is done, half the morning is gone, and the sheet says what happened but not what to do.

## Why this exists

Most dashboards answer "what happened?". The question a founder or account lead asks at 8am is "what should we do today?". Getting from one to the other takes three steps that dashboards usually skip:

1. **Join the sources by day.** Revenue from Shopify only means something next to spend from the ad platforms and sessions from GA4.
2. **Compare this week with last week.** A number with no comparison can't tell you whether to act.
3. **Turn the comparison into actions.** If checkout completion fell from 62% to 53% while traffic barely moved, the problem is on the site, not in the ads, and the dashboard should say so.

It writes one HTML file with no server and no login, so it opens anywhere and can be emailed or dropped into Slack.

## What is in here

```
generate_sample_data.py   42 days of fictional data for five sources (with planted problems)
metrics.py                Joins sources by date; daily KPIs; week windows; next-action rules
build_dashboard.py        Fills the template with the computed data
template.html             The page: KPI tiles, actions, funnel, two charts, table view
sample_data/              orders, meta_ads, google_ads, ga4, klaviyo CSVs
tests/
  test_metrics.py         Joins, MER maths, rule firing, no-alert case, HTML build
docs/
  METHOD.md               Every KPI's formula, every rule's threshold, chart choices
  screenshot.png          The page built from the sample data
```

## How it works

**KPIs** for this week against last week: revenue, orders, ad spend, **MER** (revenue ÷ total ad spend), **CAC** (ad spend ÷ new customers), site conversion, checkout completion, email's share of revenue, Meta click-through.

**Next-action rules**, most urgent first:

| Rule | Fires when | Suggested action |
| --- | --- | --- |
| Checkout | Purchases ÷ checkouts below 55% | Check payment methods, shipping costs, codes on mobile |
| Creative fatigue | Meta click-through down 15%+ week on week | Refresh hooks on the best angle |
| CAC | Cost per new customer up 20%+ | Split by channel before raising budgets |
| MER | Below target (default 2.0) | Hold spend increases |
| Conversion | Site conversion down 15%+ | Review landing pages |
| Email | Under 20% of revenue | Check core flows are live |

**The page** has KPI tiles with week-on-week change (arrows and words, never colour alone), the actions list, a funnel comparison, revenue against spend and MER against target over time (with hover tooltips), and a 14-day table view. Dark mode follows the reader's system setting.

## The trap

Chasing the top action every morning. Rules fire on week-on-week changes, so a one-off bad week can trigger the same action for seven days. Act once, note it, and look at whether the next week moves.

And don't compare MER across brands. A 2.0 MER is excellent for one margin structure and a loss for another. Set `--target-mer` from `mer-planner`, not from a benchmark.

## Install

Python 3.9+, no packages.

```bash
cd dtc-daily-dashboard
```

## Use

```bash
python3 generate_sample_data.py                         # 42 days ending 31 Jan 2027
python3 build_dashboard.py --out dashboard.html         # open it in a browser
python3 build_dashboard.py --brand "My Brand" --target-mer 2.5 --data my_exports --out dashboard.html
python3 build_dashboard.py --json                       # KPIs and actions only, no HTML
python3 -m unittest discover tests
```

| File | Columns |
| --- | --- |
| `orders.csv` | `date, orders, new_customers, revenue` |
| `meta_ads.csv` | `date, spend, impressions, clicks, purchases, purchase_value` |
| `google_ads.csv` | `date, spend, clicks, conversions, conversion_value` |
| `ga4.csv` | `date, sessions, add_to_carts, checkouts, purchases` |
| `klaviyo.csv` | `date, emails_sent, email_revenue, new_subscribers` |

On the sample data it puts a checkout problem first: completion fell from 62% to 53% while traffic fell only 8%. It also flags creative fatigue, CAC up 28% and MER under target.

## Honest limits

- **Exports, not live connections.** Someone or something has to produce the five CSVs. A scheduled AI agent with ad-platform and Shopify connectors, or a tool like Windsor.ai, can do it daily.
- **MER and CAC use total spend.** Platform-reported ROAS is not used, by design. That is more honest, but it means the page can't say which channel drove the change; use the platforms or `creative-by-angle` for that.
- **Rules are simple thresholds.** They don't know about planned events. A sale week will trip "CAC up" the week after.
- **Needs at least 14 days of data** to compare two weeks.

## Attribution

Original work. Chart design follows common accessibility practice: identity never by colour alone, plus a table view. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
