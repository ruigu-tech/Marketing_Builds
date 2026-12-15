# Engagement Case Study

Turn a finished engagement into a one-page benchmark card that the next team can beat.

## The problem

Most client engagements end with a goodbye call and a folder nobody opens. The lessons (what worked, what broke, what to do differently) live in people's heads and leave when they do. The next team repeats the same mistakes, and nobody can say whether the new engagement is going better or worse than the last.

## Who it's for

Agency leads, account managers and growth teams closing out a project, a sprint or a client.

## What it does

From a short JSON file, it writes a card with:

- **The bar:** each key metric's start, end, change and days taken, with a multiple for big moves and "worse" marked where a metric went the wrong way
- **Delivery:** deliverables complete, partial and the overall share
- **Team:** scores on Google's five Project Aristotle dynamics (psychological safety, dependability, structure and clarity, meaning, impact), the composite, and the weakest dynamic to fix first
- **After-action review:** for each area, what was meant to happen, what happened, why, and what to keep or change
- **Rules for the next engagement**

Run the same card at the end of the next engagement, and the two compare directly.

## Result

On the sample sprint, the card shows the pattern in one page: acquisition goals met early (CAC -55% in 24 days), but same-day cancellations got worse (+75%), and dependability is the weakest team dynamic. Those findings turn into four written rules for next time.

## How to run it

```bash
python case_study.py sample_data/engagement.json > case-study.md
python -m unittest discover tests
```
