# Method

```
daily ad export (14 days)
  |
  v
split per ad:  prior 7 days  |  recent 7 days
  |
  v
totals per window: CTR, frequency, CPC, hook rate
  |
  v
four signal checks  ──>  count signals per ad
  |
  v
2+ signals = flagged   (signals listed, never blended into one score)
  |
  v
report sorted by signal count, then recent spend
```

## Why it is built this way

**Windows, not trend lines.** Fitting a line through 14 noisy daily points gives false precision. Comparing two equal windows is easy to explain, easy to check in Ads Manager, and robust to one odd day.

**Totals, not averages of daily rates.** CTR for the week is total clicks divided by total impressions. Averaging seven daily CTRs would give a quiet day the same weight as a busy one.

**Two signals, not one.** Each signal on its own has an innocent explanation: CPC rises in auction-heavy weeks, frequency rises when budget rises. Two moving together in the wrong direction is the fatigue pattern.

**Signals, not a score.** The fix depends on which signals fired:

| Signals | Likely cause | Smallest fix |
| --- | --- | --- |
| Hook rate + CTR | The opening is stale | New first 3 seconds, same body |
| Frequency + CTR | Audience saturated | Broaden or swap the audience |
| CPC + CTR | Message no longer resonates | New angle |
| Frequency + CPC | Budget outgrew the audience | Lower budget or duplicate into new audience |

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `totals()` | The window's CTR, frequency, CPC, hook rate | Whether they are good |
| `scan()` | Which signals fired per ad | What to do about it |
| `report()` | Order: most signals, then highest recent spend | Pausing anything |

## Tuning

Thresholds live in `THRESHOLDS` at the top of `fatigue_scan.py`:

| Key | Default | Raise it if | Lower it if |
| --- | --- | --- | --- |
| `ctr_drop` | 0.20 | Small budgets give false flags | You want earlier warning on big spenders |
| `freq_rise` | 0.25 | Budgets change often | Audiences are small |
| `freq_max` | 3.0 | Retargeting (frequency runs high by design) | Cold prospecting on small audiences |
| `cpc_rise` | 0.25 | Seasonal auction pressure (Q4) | Stable auctions |
| `hook_drop` | 0.20 | Video sample sizes are small | You test hooks weekly |

Write down the reason whenever you change one, so the next person knows why the rule differs.

## Running it properly

1. Export the last 14 days at the ad level, broken down by day.
2. Run the scan before the twice-weekly budget review.
3. For each flagged ad, read the signals and apply the smallest fix from the table above.
4. Re-scan a week later. If the same ad flags again after a fix, retire it.
