# Creative Analysis by Angle

Find out which formats, angles and creators actually sell, using the ad names you already have.

## The problem

Ads Manager reports per ad, but creative decisions are made per idea: "do customer quotes beat discounts?", "is this creator worth rebooking?". Answering that means exporting, splitting names by hand and building pivot tables, so most teams never do it and keep briefing on gut feel.

## Who it's for

Creative strategists, media buyers and anyone briefing the next round of ads.

## What it does

If ads follow a naming convention (for example `VID_morning-ritual_Nate_v1` = format, angle, creator, version), it splits every name and totals spend, CTR, CPA and ROAS per format, angle and creator, best first. Names that break the convention are listed so the team can fix them.

## Result

On the sample account, "customer-quote" and "morning-ritual" angles return 2.3 to 2.4x while "gift-guide" and "unboxing" return under 0.6x. One creator is clearly behind the rest. Those are three briefing decisions that were invisible at the ad level.

## How to run it

```bash
python creative_analysis.py sample_data/ads.csv --pattern format_angle_creator_version --min-spend 300
python -m unittest discover tests
```

CSV columns: `ad_name, spend, impressions, clicks, purchases, revenue`. Change `--pattern` and `--sep` to match your own convention.
