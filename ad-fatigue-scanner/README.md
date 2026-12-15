# ad-fatigue-scanner

Find the ads that are wearing out, before they spend another week of budget getting worse.

An ad rarely dies in a day. It fades over a week or two: the same people see it again, fewer of them click, each click costs more, and on video fewer people stop scrolling. Ads Manager shows each of those numbers, but not the change, and not all four side by side per ad. So fatigue gets noticed when the account's results have already dropped, not when one ad started slipping.

## Why this exists

Media buyers check fatigue by comparing two date ranges in Ads Manager, ad by ad, metric by metric. On an account with 30 live ads that is a 20 to 30 minute job, so it happens weekly at best, usually after results fall.

The signals are mechanical. If click-through rate is down a fifth week on week, frequency is up a quarter and cost per click is up a quarter, the ad is tiring; no judgement is needed to see it. The judgement is what to do about it: new hook, new creative, new audience or leave it alone. This tool does the comparison so the buyer's time goes to that decision.

It reports signals rather than a single "fatigue score" on purpose. A blended score hides why an ad was flagged, and the fix depends on the why: falling hook rate points at the first three seconds, rising frequency points at the audience.

## What is in here

```
fatigue_scan.py          The scanner: loads a daily ad export, compares two 7-day windows, flags ads
sample_data/
  ads_daily.csv          14 days of fictional data for 5 ads (made by --make-sample)
tests/
  test_fatigue.py        Signal logic, stable-ad check, sample-data check
docs/
  METHOD.md              The four signals, why these thresholds, how to tune them
```

## How it works

For each ad it splits the last 14 days into the recent 7 and the prior 7, and checks four signals:

| Signal | Fires when | What it usually means |
| --- | --- | --- |
| CTR decay | Click-through rate down 20% or more | The message has stopped landing with this audience |
| Frequency creep | Frequency up 25% or more, or above 3.0 | The same people are seeing it too often |
| CPC inflation | Cost per click up 25% or more | The platform is paying more to find interested people |
| Hook rate decay (video) | 3-second views per impression down 20% or more | The opening no longer stops the scroll |

An ad with **two or more** signals is flagged. One signal alone is often noise; two moving together rarely is.

## The trap

Do not pause every flagged ad. A flagged ad that is still profitable may just need a new hook on the same body, and pausing it resets learning for nothing. Read which signals fired, then pick the smallest change that addresses them.

The reverse trap: a clean scan does not mean healthy ads. An ad can be stable and still unprofitable. Run `kill-hold-scale` for the profit question; this tool only answers "is it getting worse?".

## Install

Python 3.9+, no packages. From the repo root:

```bash
cd ad-fatigue-scanner
```

## Use

```bash
python3 fatigue_scan.py --make-sample                        # write the sample data
python3 fatigue_scan.py sample_data/ads_daily.csv            # report, ending on the latest date
python3 fatigue_scan.py sample_data/ads_daily.csv --today 2027-01-31
python3 fatigue_scan.py sample_data/ads_daily.csv --json     # machine-readable
python3 -m unittest discover tests
```

Your export needs one row per ad per day with: `date, ad, impressions, reach, clicks, spend, video_3s_views` (leave the last blank for statics). In Ads Manager: Breakdown by Day, at the Ad level, last 14 days.

On the sample data it flags 2 of 5 ads. The top one shows CTR down 28%, frequency 1.6 to 2.2, CPC up 57% and hook rate down 27%.

## Honest limits

- **Frequency from daily rows is approximate.** Summing daily reach double-counts people reached on several days, so the tool's frequency runs low compared with Ads Manager's own 7-day figure. The week-on-week change is still a fair signal; the absolute value is not.
- **Seven-day windows are noisy on small budgets.** Below a few thousand impressions a week, a single good or bad day can fire a signal. Raise the thresholds or use 14-day windows for small ads.
- **Thresholds are practitioner rules of thumb**, not research findings. See `docs/METHOD.md` to tune them.
- **It does not see creative.** It can tell you an ad is tiring, not why the creative stopped working.

## Attribution

Original work. The signals are standard paid-social metrics; the thresholds are common practitioner defaults. See the repo's [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
