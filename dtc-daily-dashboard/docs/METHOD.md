# Method

```
orders.csv   meta_ads.csv   google_ads.csv   ga4.csv   klaviyo.csv
     \             \              |             /          /
      v             v             v            v          v
              metrics.load(): one row per date, every source's columns
                               |
                               v
              metrics.daily_kpis(): revenue, spend, MER, CAC, CVR, ...
                               |
              +----------------+----------------+
              v                                 v
     window(7)  this week            window(7, offset 7)  last week
              \                                 /
               v                               v
              metrics.next_actions(): ordered rules
                               |
                               v
     build_dashboard: JSON into template.html  ──>  dashboard.html
```

## KPI formulas

| KPI | Formula | Why this one |
| --- | --- | --- |
| Revenue | Shopify revenue | The business's own number, not a platform's attribution |
| Ad spend | Meta spend + Google spend | Total cost of paid acquisition |
| MER | Revenue ÷ ad spend | Blended efficiency that can't be gamed by attribution windows |
| CAC | Ad spend ÷ new customers | What one new customer costs, across channels |
| AOV | Revenue ÷ orders | Order value trend |
| Site conversion | GA4 purchases ÷ sessions | Site health independent of traffic volume |
| Checkout completion | Purchases ÷ checkouts | Isolates the last step, where payment and shipping issues show |
| Email share | Klaviyo revenue ÷ revenue | Whether owned channels are pulling their weight |
| Meta CTR | Average of daily clicks ÷ impressions | Early creative fatigue signal |

All window figures are **ratios of totals**, so busy days count more than quiet ones.

## Rule order

Rules are ordered by how directly they point to a fix:

1. **Checkout** first: if people reach checkout and leave, no ad change will help.
2. **Creative fatigue, CAC, MER** next: paid efficiency.
3. **Conversion and email** last: slower, broader levers.

If nothing fires, the page says so, which tells you the numbers are inside their targets.

## Chart choices

| Chart | Form | Why |
| --- | --- | --- |
| Revenue and spend | Two lines, same dollar axis | Same unit, so one axis is honest; the gap between lines is the story |
| MER | One line with a dashed target | Shows how often and how far it dipped below target |
| Funnel | Paired horizontal bars, square-root length | Later stages are 2% of sessions, so a linear scale would make them invisible. The scale is labelled and the exact numbers are printed |

There's no dual-axis chart anywhere: two measures with different units get two charts.

## Tuning

Targets are in `DEFAULT_TARGETS` in `metrics.py`; `--target-mer` overrides MER from the command line. Set MER from `mer-planner`, checkout completion from your own 90-day average, and the email share from what your flows earned in a good month.

## Running it properly

1. Schedule the five exports for early morning, covering the last 42 days.
2. Build the page and post it, or post the `--json` actions to Slack.
3. Take the top action into standup with an owner (see `meeting-to-actions`).
4. Don't re-act on the same action for a week; check whether the next week's numbers moved.
