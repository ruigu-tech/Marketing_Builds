# budget-pacing

Is each channel on track to spend this month's budget? Answered in a second, with the daily budget that fixes it.

Monthly budgets drift quietly. Meta runs hot because the algorithm found cheap conversions. Performance Max runs cold because of a feed issue. Nobody notices until the last week, when the choice is between a scramble to spend and an awkward call about going over. Pacing is simple arithmetic, but it needs the plan and the actuals side by side for every channel, every few days, and that is the part that gets skipped.

## Why this exists

The question isn't just "how much have we spent?". It's three things:

1. **Where should we be by now?** Budget × days elapsed ÷ days in month.
2. **Where will we land if nothing changes?** Spend so far ÷ days elapsed × days in month.
3. **What daily budget lands us on plan?** Budget left ÷ days left.

The third number is the one people act on. With it, pacing turns from a report into a list of budget changes.

## What is in here

```
pacing.py                Pacing maths and report
sample_data/
  plan.csv               Monthly budget per channel (fictional)
  spend.csv              Daily spend per channel, 1 to 18 January (fictional)
tests/
  test_pacing.py         On-pace maths, over-pace, other months ignored
docs/
  METHOD.md              Formulas, status bands, how to tune
```

## How it works

For each channel:

| Column | Formula |
| --- | --- |
| Spent | Sum of spend this month up to and including today |
| Should have spent | Budget × day of month ÷ days in month |
| Pace | Spent ÷ should have spent. 90 to 110% is "on pace" |
| Month-end forecast | Spent ÷ day of month × days in month |
| Daily budget to land on plan | (Budget − spent) ÷ days left |

Channels furthest off pace are listed first.

## The trap

Correcting every wobble. Spend is lumpy: weekends, a creative launch, a sale. A channel at 108% on day 5 is noise; at 118% on day 18 it is a trend. Act on the forecast in the second half of the month, and on anything over ±20% earlier.

The other trap is pacing to budget when the channel is unprofitable. Spending exactly to plan on a losing channel is not success. Check `dtc-daily-dashboard` or `kill-hold-scale` before raising an under-paced channel.

## Install

Python 3.9+, no packages.

```bash
cd budget-pacing
```

## Use

```bash
python3 pacing.py sample_data/plan.csv sample_data/spend.csv --today 2027-01-18
python3 pacing.py sample_data/plan.csv sample_data/spend.csv --json
python3 -m unittest discover tests
```

- `plan.csv`: `channel, monthly_budget`
- `spend.csv`: `date, channel, spend` (one row per channel per day; other months are ignored)

On the sample (day 18 of 31), Meta is at 118% of pace and heading about $5,500 over, while Performance Max is at 69%. The report gives each channel's daily budget to finish the month on $54,250.

## Honest limits

- **Linear pacing assumes even days.** If you plan a big sale in the last week, linear "should have spent" will say you are over-pacing early. Use a weighted plan if your month is uneven (see `docs/METHOD.md`).
- **Today counts as a full day.** Run it in the evening, or pass yesterday's date in the morning.
- **Channel names must match** between the two files.

## Attribution

Original work; standard budget pacing arithmetic. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
