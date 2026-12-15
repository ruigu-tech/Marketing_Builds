# Method

```
price, costs, discount, gifts, fees
  |
  v
first-order contribution          repeat-order contribution
  \                                  /
   v                                v
   for n = 1 .. horizon:  cumulative += alive x contribution(n);  alive *= retention
  |
  v
lifetime contribution = max CAC          payback = first n with cumulative >= CAC
  |
  v
bisection on retention r in [0, 1]:  first + repeat x (r + r^2 + ... + r^(h-1)) = CAC
  |
  v
break-even retention (the number to watch)
```

## Worked example (the sample)

| Item | Value |
| --- | --- |
| Price | $36 |
| First order | Free (discount 1.0) plus $9 of gifts |
| Costs per order | $11 product + $6 shipping |
| Fees | 3% of price paid |
| First-order contribution | $0 − 11 − 6 − 9 − 0 = **−$26.00** |
| Repeat contribution | 36 − 11 − 6 − 1.08 = **$17.92** |
| At 62% retention, 12 orders | Lifetime contribution **$3.09** |
| CAC | $33, so profit per customer is **−$29.91** |
| Break-even retention | **about 78%** |

The offer would need almost four in five customers to place every next order. Few subscription brands sustain that, so the offer should be redesigned: smaller first-order gift, gifts moved to order 2 or 3, or a lower CAC.

## Why it is built this way

**Contribution, not revenue.** Revenue LTV flatters free-first-order offers because it ignores the cost of the free order. Contribution starts negative, which is the truth.

**Break-even retention as the headline.** Teams argue about LTV; they can watch a retention rate. Turning the model into one threshold makes it operational.

**Bisection.** The break-even equation has no neat closed form with a finite horizon. Bisection is simple, exact to many decimals, and easy to check.

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `contribution()` | Money left per order | Fixed costs |
| `economics()` | Lifetime value, payback, break-even retention | Whether retention is realistic |
| `report()` | The written break-even condition | Who owns it |

## Running it properly

1. Run it before any new offer launches, at three retention rates.
2. Write the break-even retention (and the matching break-even order count) into the launch brief, with an owner.
3. Set `subscription-churn-monitor` to those numbers.
4. Re-run monthly with real retention from `shopify-cohort-ltv`.
