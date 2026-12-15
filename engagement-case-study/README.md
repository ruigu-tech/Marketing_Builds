# engagement-case-study

Turn a finished engagement into a one-page benchmark card that the next team can be measured against.

Most client engagements end with a goodbye call and a folder nobody opens again. The lessons (what worked, what broke, what to do differently) live in people's heads and leave when they do. The next team repeats the same mistakes, and nobody can say whether the new engagement is going better or worse than the last, because the last one was never measured in a form that can be compared.

## Why this exists

A useful close-out answers four questions, in a fixed format so it can be compared next time:

1. **What did we move, how far, and how fast?** Each key metric's start, end, change and days taken.
2. **Did we deliver what we planned?** Deliverables complete, partial, and the share shipped.
3. **How did the team work?** A score on the five team dynamics Google's Project Aristotle found matter most: psychological safety, dependability, structure and clarity, meaning, and impact.
4. **What do we keep and change?** An after-action review: what was meant to happen, what happened, why, and what to do next time.

A fixed format matters more than a perfect one. When every engagement ends with the same card, patterns across engagements become visible: dependability is low every time, or retention work always slips.

## What is in here

```
case_study.py            Engagement JSON to benchmark card (Markdown)
sample_data/
  engagement.json        A fictional 6-week subscription sprint
tests/
  test_case.py           Metric direction, composite score, weakest dynamic, delivery share
docs/
  METHOD.md              The card's sections, scoring the team, running the review
```

## How it works

| Section | Built from |
| --- | --- |
| The bar | Each metric's start and end; % change; a multiple when it is 3x or more; marked "worse" if it moved the wrong way (`"better": "up"` or `"down"`) |
| Deliverables | Complete ÷ total, and the partial count |
| Team | Five dynamics scored 1 to 5; composite = average; the weakest one named as the first thing to fix |
| After-action review | One row per area: planned, happened, why, keep or change |
| Rules | Numbered rules for the next engagement |

## The trap

Writing the card to look good. A card that shows only wins teaches nothing, and the next team will trust it less. The sample shows acquisition targets met early and a retention metric that got worse. That honesty is what makes the card useful. Run the team scoring anonymously before the review so the scores aren't negotiated in the room.

## Install

Python 3.9+, no packages.

```bash
cd engagement-case-study
```

## Use

```bash
python3 case_study.py sample_data/engagement.json > case-study.md
python3 case_study.py sample_data/engagement.json --json
python3 -m unittest discover tests
```

The JSON holds: `name, summary, start, end, days, team_size, outcome, metrics[], deliverables{}, team_scores{}, aar[], rules[]`. Copy the sample and replace the values.

On the sample sprint the card shows the pattern on one page: acquisition goals met early (CAC down 55% in 24 days), same-day cancellations worse (up 75%), and dependability the weakest team dynamic. Those findings become four written rules for next time.

## Honest limits

- **Self-reported team scores.** They reflect how the team felt, which is useful but not objective. Anonymous scoring helps.
- **Metrics need the same definitions next time,** or the comparison is meaningless. Write the definitions into the JSON's metric names.
- **It formats; it doesn't analyse.** The insight comes from the review conversation. The card makes sure it's written down.

## Attribution

Original work. The team dynamics come from Google re:Work's Project Aristotle; the review questions follow the US Army After-Action Review format. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
