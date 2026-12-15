# kill-hold-scale

A clear, consistent decision for every ad: cut it, keep watching, or give it more budget.

Every media buyer makes this call dozens of times a week, and every buyer makes it with a different threshold. One cuts after $50, another lets an ad spend $500 "to be sure". Good ads get killed in their first noisy days; bad ones keep spending because nobody set a line. This tool writes the line down, scales it to the account's target CPA, and explains each verdict in one sentence.

## Why this exists

The decision has two failure modes, and teams usually only guard against one.

- **Cutting too early** throws away ads that would have worked. In the first two or three days, and before an ad has spent around one target CPA, the platform is still learning and results are mostly noise.
- **Cutting too late** wastes budget on ads that have had a fair chance. An ad that has spent twice the target CPA without a sale is unlikely to recover.

A rule tied to target CPA works for any account size. "$60 with no sale" means nothing on its own; "2x a $30 CPA with no sale" means the same thing on every account.

## What is in here

```
kill_hold_scale.py       Decision rules and report
sample_data/
  ads.csv                8 fictional ads with spend, purchases, revenue, days live
tests/
  test_khs.py            One test per decision path
docs/
  METHOD.md              The rules, why these lines, how to tune them
```

## How it works

Rules are checked in this order; the first that matches decides:

| Order | Decision | Rule |
| --- | --- | --- |
| 1 | **Too early** | Live under 3 days, or spent under 1x target CPA |
| 2 | **Cut** | Spent 2x target CPA or more with no purchase |
| 3 | **Cut** | CPA above 1.5x target, after spending 3x target CPA |
| 4 | **Scale** | CPA at or under target, ROAS at or over target, 3+ purchases |
| 5 | **Hold** | Anything else |

The report lists cuts first, then scales, with the spend at stake and a one-line reason per ad.

## The trap

Do not apply it to tests whose goal is learning, not return. A new audience or a new angle might deserve more than 2x CPA before a verdict, because the learning is the point. Mark those ads, run them separately, and decide them by hand.

And do not treat "Scale" as "double the budget today". Hand scaling candidates to `scaling-planner`, which raises budget in steps with stop rules.

## Install

Python 3.9+, no packages.

```bash
cd kill-hold-scale
```

## Use

```bash
python3 kill_hold_scale.py sample_data/ads.csv --target-cpa 30 --target-roas 2.0
python3 kill_hold_scale.py sample_data/ads.csv --target-cpa 30 --json
python3 -m unittest discover tests
```

CSV columns: `ad, days_live, spend, purchases, revenue`. Export at the ad level for the last 7 to 14 days.

On the sample (target CPA $30) it finds 5 ads to cut, holding $2,665 of spend, and 2 to scale. It also stops a 2-day-old ad being judged too early.

## Honest limits

- **Attribution is whatever your platform reports.** If Meta over- or under-counts purchases, the verdicts inherit the error. Cross-check big calls against Shopify or GA4.
- **It ignores ad-set effects.** An ad can look weak because its ad set's audience is weak. Check before cutting the only ad in an ad set.
- **Thresholds are practitioner heuristics**, not research. "2x CPA" is common practice; your account may need 1.5x or 3x.
- **Purchases only.** Lead-gen accounts can use it by putting leads in `purchases` and lead value in `revenue`.

## Attribution

Original work; thresholds are common practitioner rules of thumb. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
