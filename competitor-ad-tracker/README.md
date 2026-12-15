# competitor-ad-tracker

See what your competitors launched, stopped and kept running since last week, and what that says about what is working for them.

Checking competitors in the Meta Ad Library is useful but tedious, so it happens once at the start of an account and never again. A single snapshot tells you little. The signal is in the changes: what they started testing, what they gave up on, and which ads they've paid to keep running for months. That last group is as close as you can get to seeing a competitor's winners.

## Why this exists

Advertisers don't keep paying for losers. An ad that has run for 100+ days is almost certainly profitable for its owner. New ads show what a competitor is testing; stopped ads hint at what failed. Comparing two weekly snapshots turns the Ad Library from a gallery into a feed of competitor decisions.

The tool also counts the most common words in new hooks, which is often the fastest way to see a category converging on an angle.

## What is in here

```
ad_tracker.py            Snapshot comparison, longest-running ads, hook words
sample_data/
  week_01.csv            Fictional snapshot of 3 competitors' active ads
  week_02.csv            The same, a week later
tests/
  test_tracker.py        New, stopped, longest-running and hook words on the sample
docs/
  METHOD.md              What each signal means, collecting snapshots, reading the output
```

## How it works

| Output | How |
| --- | --- |
| New ads | In this week's snapshot, not last week's |
| Stopped ads | In last week's, not this week's |
| Running longest | Days since `started`, top 5 across all competitors |
| Per competitor | Active ads and new ads this week |
| Hook words | Most common words in the first sentence of new ads, ignoring common filler words |

## The trap

Copying the longest-running ad. It works for them, with their brand, audience and offer. Study why it works (the angle, the proof, the structure) and brief your own version. Copying their words also makes you look like them, which helps them more than you.

And remember the Ad Library shows ads, not results. A long-running ad might be a brand awareness ad its owner runs regardless of return. Treat it as a strong hint, not proof.

## Install

Python 3.9+, no packages.

```bash
cd competitor-ad-tracker
```

## Use

```bash
python3 ad_tracker.py sample_data/week_01.csv sample_data/week_02.csv --today 2027-01-14
python3 ad_tracker.py last_week.csv this_week.csv --json
python3 -m unittest discover tests
```

CSV columns: `ad_id, competitor, started, format, body, landing_url`. The `ad_id` must be stable between snapshots (the Ad Library's library ID is).

In the sample week, two competitors launched three new ads that all lead with the same angle: cafe price against home price ("Ours costs 90 cents"). One competitor's longest-running ad, at 122 days, uses that angle too, and it dropped its discount-code ad. That is a clear brief: the category is converging on per-cup value.

## Honest limits

- **You have to collect the snapshots.** The Meta Ad Library can be exported by hand, by a scraper (check the platform's terms), or by an AI agent with browser access.
- **Active ads only.** An ad paused and restarted can look new.
- **The Ad Library doesn't show spend or results** for most commercial ads in most regions, so "longest running" is a proxy for success, not a measure of it.

## Attribution

Original work. Designed for exports of the public Meta Ad Library. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
