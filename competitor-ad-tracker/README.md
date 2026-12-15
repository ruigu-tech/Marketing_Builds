# Competitor Ad Tracker

See what your competitors launched, stopped and kept running since last week.

## The problem

Checking competitors in the Meta Ad Library is useful but tedious, so it happens once at the start of an account and never again. The signal is in the changes: what they started testing, what they gave up on, and which ads they have paid to keep running for months, which are almost certainly their winners.

## Who it's for

Creative strategists, media buyers and founders who want a weekly read on their category.

## What it does

Compares two snapshots of competitors' active ads and reports:

- active and new ads per competitor
- **ads running longest**, the likely winners worth studying
- **new ads** (what they're testing)
- **stopped ads** (what probably didn't work)
- the most common words in new hooks (the angle the category is moving to)

## Result

In the sample week, two competitors launched three new ads that all lead with the same angle: cafe price against home price ("Ours costs 90 cents"). One competitor's longest-running ad, at 122 days, uses the same angle, and it dropped its discount-code ad. That is a clear brief: the category is converging on per-cup value.

## How to run it

```bash
python ad_tracker.py sample_data/week_01.csv sample_data/week_02.csv --today 2027-01-14
python -m unittest discover tests
```

CSV columns: `ad_id, competitor, started, format, body, landing_url`. Save one export per week from the Meta Ad Library, by hand or with a scraper or AI agent, and compare the latest two.
