# Budget Pacing

Are we on track to spend this month's budget? Per channel, in seconds.

## The problem

Monthly budgets drift. Meta overspends while Performance Max underspends, and nobody notices until the last week. Then it's either a scramble to spend or an awkward call with the client about going over.

## Who it's for

Account managers and media buyers who own a monthly budget across several channels.

## What it does

For each channel it shows spend to date, where spend should be by now, pace, the month-end forecast at the current rate, and **the daily budget that lands it exactly on plan**. Channels furthest off pace come first.

## Result

On the sample month (day 18 of 31), Meta is at 118% of pace, heading $5,500 over, and PMax is at 69%. The report gives the daily budget for each that brings the month back to $54,250.

## How to run it

```bash
python pacing.py sample_data/plan.csv sample_data/spend.csv --today 2027-01-18
python -m unittest discover tests
```

`plan.csv` needs `channel, monthly_budget`; `spend.csv` needs `date, channel, spend` (one row per channel per day).
