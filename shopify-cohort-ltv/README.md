# shopify-cohort-ltv

Do customers come back, and what is a customer worth over time? Answered from a plain orders export.

Most brands judge acquisition on first-order revenue, because that is what the ad platforms and daily dashboards show. Whether those customers return, how soon, and what they're worth after six months sits in the order history, and turning it into a cohort table takes a spreadsheet nobody has time for. So brands either overpay for one-time buyers or underspend on customers who would have come back.

## Why this exists

A cohort table answers three questions a blended repeat rate hides:

1. **Is retention getting better or worse?** A 29% repeat rate overall can hide autumn customers returning at 36% and December customers at 21%.
2. **What is a customer worth by month 3 or 6?** That number, not first-order value, sets how much you can pay to acquire one (see `offer-economics` and `mer-planner`).
3. **When do people come back?** The median days to a second order is when post-purchase and replenishment emails should land.

## What is in here

```
cohort_ltv.py            Cohort builder, retention and LTV tables, repeat stats
sample_data/
  orders.csv             About 900 fictional customers, Jul 2026 to Jan 2027 (made by --make-sample)
tests/
  test_cohort.py         Retention, LTV curve, immature cohorts, repeat rate, days to 2nd order
docs/
  METHOD.md              Definitions, why "blank" is not "zero", how to read the tables
```

## How it works

1. Each customer's cohort is the calendar month of their first order.
2. **Retention:** the share of a cohort with at least one order in month 0, 1, 2 and so on after their first (M0 is always 100%).
3. **LTV curve:** cumulative revenue per customer in the cohort, month by month.
4. Months a cohort hasn't reached yet are left **blank, not zero**, so young cohorts don't look like failures.
5. Overall repeat rate, and the median days between first and second order.

## The trap

Comparing young and old cohorts on totals. December's customers have had one month to come back; July's have had six. Compare cohorts at the same month (M1 against M1, M3 against M3), never on lifetime totals.

And remember revenue LTV isn't profit. Multiply by gross margin before comparing it with CAC.

## Install

Python 3.9+, no packages.

```bash
cd shopify-cohort-ltv
```

## Use

```bash
python3 cohort_ltv.py --make-sample
python3 cohort_ltv.py sample_data/orders.csv --months 6
python3 cohort_ltv.py sample_data/orders.csv --json
python3 -m unittest discover tests
```

CSV columns: `order_id, customer_id, created_at, total`. From Shopify's orders export, rename `Email` (or `Customer ID`) to `customer_id`, `Created at` to `created_at` and `Total` to `total`, and keep one row per order. Line-item exports repeat each order once per item, so remove duplicate order IDs first.

On the sample, 29% of customers order more than once, with a median 31 days to the second order. September and October cohorts kept more customers in month 1 (35 to 36%) than December's (21%).

## Honest limits

- **Revenue, not margin.** LTV here is revenue per customer. Apply your gross margin before using it for CAC limits.
- **Refunds and cancellations** are only removed if your export removes them.
- **Guest checkouts** with different emails count as different customers, which understates repeat rates.
- **Calendar months** give uneven cohort sizes around holidays. Weekly cohorts are a simple change if you need them (see `docs/METHOD.md`).

## Attribution

Original work; standard cohort analysis. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
