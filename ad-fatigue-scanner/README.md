# Ad Fatigue Scanner

Find the ads that are wearing out, before they waste another week of budget.

## The problem

Ads stop working gradually: people see them too often, stop clicking, and each click costs more. In Ads Manager it is easy to miss until results fall off a cliff, because you have to compare two date ranges ad by ad.

## Who it's for

Media buyers running Meta (or any platform with daily ad-level exports).

## What it does

Compares each ad's last 7 days with the 7 days before on four signals: CTR down 20%+, frequency up 25%+ (or over 3.0), CPC up 25%+, and for video, hook rate (3-second views per impression) down 20%+. Ads with two or more signals are flagged. The signals are listed, not blended into a score, so you decide what to do.

## Result

On the sample account it flags 2 of 5 ads. The top one has CTR down 28%, CPC up 57% and hook rate down 27%, while the other three are stable. Checking this by hand takes 20 to 30 minutes per account.

## How to run it

```bash
python fatigue_scan.py --make-sample
python fatigue_scan.py sample_data/ads_daily.csv
python -m unittest discover tests
```

Your export needs: `date, ad, impressions, reach, clicks, spend, video_3s_views` (leave the last blank for statics). Thresholds are in `THRESHOLDS` at the top of the script.
