# Shopify Cohort and LTV Report

Do customers come back, and what is a customer actually worth? From a plain orders export.

## The problem

Most brands judge ads on first-order revenue because that's what the dashboards show. Whether customers return, and how much they're worth after six months, sits in the order history and needs a spreadsheet nobody has time to build. So brands either overpay for one-time buyers or underspend on customers who would have come back.

## Who it's for

DTC founders, growth leads and analysts with a Shopify (or any) orders export.

## What it does

- Groups customers by the month of their first order.
- **Retention table:** the share of each cohort ordering again in month 1, 2, 3 and so on.
- **LTV curve:** revenue per customer to date, month by month, for every cohort.
- Repeat rate and median days to the second order. That number is when your post-purchase emails should land.

## Result

On the 900-customer sample, 29% order more than once, with a median 31 days to the second order. September and October cohorts kept more customers than December's, which is the kind of change you would miss in a blended repeat rate.

## How to run it

```bash
python cohort_ltv.py --make-sample
python cohort_ltv.py sample_data/orders.csv --months 6
python -m unittest discover tests
```

CSV columns: `order_id, customer_id, created_at, total`. Shopify's orders export works once you rename `Email` to `customer_id`, `Created at` to `created_at` and `Total` to `total`.
