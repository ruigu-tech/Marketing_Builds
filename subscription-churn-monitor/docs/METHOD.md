# Method

```
subscriptions.csv
  |
  v
weekly cohort = Monday of the week each subscription started
  |
  v
per cohort:  same-day cancel rate | cancelled so far | share with N+ paid orders
  |
  v
mature?  cohort age >= 30 days x (N - 1)  ──no──>  "too new"
  |
  v
ALARM 1: latest week same-day rate >= 15% and >= 1.5x first week
ALARM 2: mature cohorts' break-even share < required share
  |
  v
report (+ exit code 1 if any alarm)
```

## Why it is built this way

**Weekly cohorts.** Offers and acquisition changes happen weekly. Monthly cohorts blur a bad week into a good month.

**Same-day cancellations as the early signal.** They show up within a day of signup, while the break-even signal takes months. Watching both gives early warning and a final verdict.

**Maturity before judging.** A two-week-old cohort has 0% at three orders because it hasn't had the chance yet. Judging it would trigger false alarms every week. Excluding immature cohorts from the break-even check, and saying "too new" in the table, keeps the alarm meaningful.

**Exit codes.** A monitor that needs someone to read it every week stops getting read. Exit code 1 lets a cron job or agent post only when something is wrong.

## Setting the inputs

| Input | Where it comes from |
| --- | --- |
| `--breakeven-orders` | `offer-economics`: the payback order at your real CAC |
| `--required-share` | `offer-economics`: the retention needed, turned into "share of subscribers reaching N orders". For example, 62% retention per order means about 38% reach order 3 |
| Same-day threshold | 15% default; set it to about twice your normal rate |

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `analyse()` | Per-week rates, maturity, alarms | Why customers cancel |
| `report()` | What the team reads | Whether to change the offer |
| Exit code | Whether a scheduled job should notify | Who acts |

## Running it properly

1. Before launching an offer, run `offer-economics` and write down the break-even orders and required share, with a named owner.
2. Export subscriptions weekly and run the monitor on a schedule.
3. On a same-day alarm, check the offer page and the first-order gift structure. Deal-hunters respond to front-loaded value.
4. On a break-even alarm, change the offer or cut acquisition spend. Do not wait for "more data": the data is mature by definition.
