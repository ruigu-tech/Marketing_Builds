# Method

```
orders.csv (one row per order)
  |
  v
group orders by customer, sort by date
  |
  v
cohort = month of first order        age = latest month in data - cohort month
  |
  v
for k = 0 .. months:
   retention[k] = customers with an order in month k / cohort size     (blank if k > age)
   ltv[k]       = cumulative revenue to month k / cohort size          (blank if k > age)
  |
  v
repeat rate = customers with 2+ orders / all customers
median days to 2nd order
```

## Definitions

| Term | Meaning |
| --- | --- |
| Cohort | All customers whose first order fell in the same calendar month |
| M0 | The month of the first order (retention is 100% by definition) |
| Retention Mk | Share of the cohort who ordered at least once in the k-th month after M0 |
| LTV Mk | Total revenue from the cohort up to and including month k, divided by cohort size |
| Repeat rate | Share of all customers with two or more orders, ever |

Retention counts people, not orders: a customer ordering twice in M2 counts once.

## Why blank, not zero

If the data ends in January, the December cohort has no M2 yet. Showing 0% there would make it look like nobody came back. Leaving the cell blank keeps young cohorts honest and makes the table read as a triangle, which is what a cohort table should look like.

## Reading the tables

- **Read down a column** to see whether retention at the same age is improving. This is the most important read.
- **Read across a row** to see how fast a cohort decays and where it flattens; the flat part is your loyal base.
- **Compare the LTV curve with CAC**, after margin: the month where LTV × margin passes CAC is your payback month.

## Tuning

- `--months` sets how many months after M0 to show (default 6).
- **Weekly cohorts:** replace `month_index()` with an ISO week number to see the effect of a single campaign or offer change.

## Running it properly

1. Export all orders (not line items) for at least six months.
2. Run monthly, after month end.
3. Compare the newest full cohort's M1 with the previous three cohorts' M1. A drop of 5 points or more is worth investigating: offer change, product issue, or a new acquisition channel bringing lower-intent buyers.
4. Feed the M3 or M6 LTV (× margin) into `offer-economics` and `mer-planner`.
