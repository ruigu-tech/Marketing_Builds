# Kill, Hold or Scale

A clear decision for every ad: cut it, keep watching, or give it more budget.

## The problem

Media buyers make the same call dozens of times a week, and they make it inconsistently: one person cuts after $50, another lets a dud spend $500. Without a written rule, good ads get killed too early and bad ones run too long.

## Who it's for

Anyone managing paid social or search budgets who wants a consistent rule the whole team uses.

## What it does

Applies four rules, all scaled to your target CPA so they work for any account:

| Decision | Rule |
| --- | --- |
| Too early | Spent under 1x target CPA, or live under 3 days |
| Cut | Spent 2x target CPA with no purchase, or CPA above 1.5x target after 3x target CPA spent |
| Scale | CPA at or under target, ROAS at or above target, 3+ purchases |
| Hold | Everything else |

## Result

On the sample account (target CPA $30) it finds 5 ads to cut, holding $2,665 of spend, and 2 to scale. It also stops one 2-day-old ad from being judged too early.

## How to run it

```bash
python kill_hold_scale.py sample_data/ads.csv --target-cpa 30 --target-roas 2.0
python -m unittest discover tests
```

Your CSV needs: `ad, days_live, spend, purchases, revenue` (export the ad level from Ads Manager for the last 7 to 14 days).
