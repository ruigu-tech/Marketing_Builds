# Subscription Churn Monitor

An early warning for the two things that quietly kill a subscription offer.

## The problem

A generous first-order offer (free product, big gifts) can make acquisition look brilliant while the business loses money every week. The offer only works if enough subscribers stay for the orders that pay back their acquisition cost. Teams track signups daily, but rarely write down the break-even condition, so nobody notices when it's breached. The early signal is people cancelling the same day they subscribe.

## Who it's for

Subscription brands and the agencies running their acquisition.

## What it does

- **Same-day cancellation rate** per weekly cohort, with an alarm when the latest week is 15%+ and well above the starting rate.
- **Break-even check:** you set the order count that pays back CAC (from `offer-economics`) and the share of subscribers who must reach it. It checks every cohort old enough to have had the chance, and raises an alarm if the share falls short.
- Marks young cohorts "too new" instead of showing misleading zeros.

## Result

In the sample, a more generous offer starts in week 9. Signups jump, and same-day cancellations climb from 10% to 29%. The monitor raises the alarm in the latest week, weeks before those cohorts are old enough to show the loss in revenue.

## How to run it

```bash
python churn_monitor.py --make-sample
python churn_monitor.py sample_data/subscriptions.csv --breakeven-orders 3 --required-share 0.35
python -m unittest discover tests
```

CSV columns: `subscription_id, created_at, cancelled_at, orders_paid` (from ReCharge, Skio, Shopify Subscriptions or similar). The script exits with code 1 when an alarm fires, so it can run on a schedule and notify you.
