# Method

```
plan.csv  (channel, monthly budget)      spend.csv  (date, channel, spend)
        \                                   /
         v                                 v
          per channel: spent this month up to today
                       |
                       v
     should-have-spent = budget x day / days in month
     pace              = spent / should-have-spent
     forecast          = spent / day x days in month
     daily to land     = (budget - spent) / days left
                       |
                       v
       status: under (< 90%) | on pace | over (> 110%)
                       |
                       v
        report sorted by distance from 100% pace
```

## Why it is built this way

**Pace as a ratio, not a gap.** "$3,000 over" means different things on a $5,000 and a $50,000 channel. A ratio lets you compare channels at a glance.

**The fix is in the report.** The last column, the daily budget to land on plan, turns a status report into an action. It also stops over-correction: the change is spread over the days left, not dumped into tomorrow.

**Sorted by distance from plan.** The channel that needs attention is at the top, whichever direction it is off.

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `pace()` | Spent, expected, pace, forecast, daily fix | Whether the channel deserves its budget |
| Status bands | under / on pace / over | When to act (see the trap in the README) |
| `report()` | Order and totals | Budget changes in the ad platforms |

## Tuning

- **Status band:** 90 to 110% is the default. Tighten to 95 to 105% for large budgets late in the month.
- **Uneven months:** replace the linear "should have spent" with a weighted plan. For example, give each day a weight (1.0 normal, 2.0 sale days) and use cumulative weight ÷ total weight instead of day ÷ days in month.
- **Weekly budgets:** pass the week's total as the "monthly" budget and run it on a 7-day window.

## Running it properly

1. Export daily spend per channel each morning (or let a scheduled job do it).
2. Run with yesterday's date before standup.
3. In the first half of the month, act only on channels beyond ±20%.
4. In the second half, set each channel's daily budget to the "land on plan" figure, unless the channel is unprofitable.
