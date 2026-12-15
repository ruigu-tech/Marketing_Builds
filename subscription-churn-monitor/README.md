# subscription-churn-monitor

An early warning for the two things that quietly kill a subscription offer.

A generous first-order offer (free product, a pile of gifts) can make acquisition look brilliant while the business loses money every week. The offer only works if enough subscribers stay for the orders that pay back what it cost to win them. Teams watch signups daily. Few write down the break-even condition, and fewer check it, so nobody notices when it breaks. The earliest sign is usually people cancelling the same day they subscribe.

## Why this exists

Two numbers tell you whether a subscription offer is healthy, and neither shows on a standard dashboard:

1. **Same-day cancellation rate.** People who subscribe and cancel within 24 hours came for the deal, not the product. When this rate climbs, the offer is attracting the wrong buyers. You can see it within days, long before revenue shows it.
2. **Share reaching break-even.** If an offer needs three paid orders to cover its acquisition cost, what share of each cohort gets there? That is the offer's real report card, but it takes months to show, so it needs to be checked automatically.

Writing the break-even condition down and checking it weekly is the difference between catching a bad offer in week 3 and in month 3.

## What is in here

```
churn_monitor.py         Weekly cohorts, same-day cancellations, break-even share, alarms
sample_data/
  subscriptions.csv      17 weeks of fictional subscriptions (made by --make-sample)
tests/
  test_churn.py          Same-day alarm; break-even alarm on mature cohorts only
docs/
  METHOD.md              Definitions, maturity rule, setting the break-even inputs
```

## How it works

Subscriptions are grouped into weekly cohorts by start date. For each week:

| Column | Meaning |
| --- | --- |
| Same-day cancel | Cancelled within 24 hours of subscribing |
| Cancelled so far | Cancelled at any point up to now |
| Reached break-even | Paid at least `--breakeven-orders` orders. Shown as "too new" until the cohort has had about a month per order to get there |

**Alarms:**

- Same-day cancellations in the latest week are 15% or more and at least 1.5 times the first week's rate.
- Across mature cohorts, the share reaching break-even is below `--required-share`.

The script exits with code 1 when an alarm fires, so a scheduled job can notify you.

## The trap

Celebrating signups. When an offer gets more generous, signups jump and every daily dashboard turns green. In the sample, the week a bigger offer launches, signups rise by about 60% and same-day cancellations start climbing from 10% towards 29%. The signup chart says scale it; this monitor says stop and look.

The second trap is setting `--breakeven-orders` by feel. Take it from `offer-economics`, which works it out from price, costs and CAC.

## Install

Python 3.9+, no packages.

```bash
cd subscription-churn-monitor
```

## Use

```bash
python3 churn_monitor.py --make-sample
python3 churn_monitor.py sample_data/subscriptions.csv --breakeven-orders 3 --required-share 0.35
python3 churn_monitor.py sample_data/subscriptions.csv --json
python3 -m unittest discover tests
```

CSV columns: `subscription_id, created_at, cancelled_at, orders_paid` (leave `cancelled_at` blank for active subscriptions). Recharge, Skio, Loop and Shopify Subscriptions can all export this with light renaming.

## Honest limits

- **"A month per order" is a rough maturity rule.** For 2-weekly deliveries, halve it; edit the maturity line in `analyse()`.
- **Same-day cancellations include genuine mistakes** (wrong plan, duplicate order). The trend matters more than the level.
- **Paused subscriptions** count as active unless your export marks them as cancelled.
- **It does not know why people cancel.** Pair it with cancellation-survey answers in `voc-miner`.

## Attribution

Original work. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
