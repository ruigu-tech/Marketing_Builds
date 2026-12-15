# Method

```
revenue x gross margin = gross profit
  |
  v
gross profit - fixed costs - profit target = max ad spend
  |                                     \
  | (<= 0: target impossible, stop)      v
  v                                  revenue / max ad spend = MER to hold
gross profit - fixed costs = spend at zero profit  ──>  revenue / that = break-even MER
  |
  v
revenue / AOV = orders;  orders x new share = new customers
  |
  v
max ad spend / new customers = max CAC
```

## Worked example (the sample)

| Step | Value |
| --- | --- |
| Revenue | $150,000 |
| Gross profit (62%) | $93,000 |
| Fixed costs | $38,000 |
| Profit target | $15,000 |
| Maximum ad spend | 93,000 − 38,000 − 15,000 = **$40,000** (27% of revenue) |
| MER to hold | 150,000 ÷ 40,000 = **3.75** |
| Break-even MER | 150,000 ÷ 55,000 = **2.73** |
| Orders | 150,000 ÷ 54 ≈ 2,778 |
| New customers (60%) | ≈ 1,667 |
| Maximum CAC | 40,000 ÷ 1,667 ≈ **$24.00** |

## Why it is built this way

**Start from profit, not from last month's budget.** Budgets copied forward drift from what the business can afford. Deriving spend from margin and costs resets the conversation every period.

**Two MER lines.** The target line is where the plan is met; the break-even line is where the month starts losing money. The space between them is the team's room to test.

**A CAC line too.** MER mixes new and returning customers. A CAC ceiling stops returning-customer revenue from hiding expensive acquisition.

## What "margin" should include

| Include | Exclude (these are fixed costs) |
| --- | --- |
| Product cost | Salaries |
| Shipping and packaging | Software subscriptions |
| Payment processing fees | Rent |
| Average returns and refunds | Agency retainers |
| Free gifts and discounts | |

## Running it properly

1. At the start of each month, run it with that month's revenue goal and expected margin.
2. Give the media team the MER line, the break-even line and the CAC ceiling, not just a budget.
3. Check daily MER on `dtc-daily-dashboard` (pass `--target-mer`).
4. If MER stays between the two lines for a week, hold spend; below break-even for three days, cut.
