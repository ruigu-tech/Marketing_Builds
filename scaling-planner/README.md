# scaling-planner

A day-by-day plan for raising a campaign's budget without breaking what is working.

A campaign hits its numbers. Someone doubles the budget overnight. Results fall apart, the budget gets cut back, and the team concludes the campaign "stopped working". Usually it was the jump that broke it: delivery systems need time to find more people at the same cost, and audiences saturate. This tool turns "scale it" into a dated schedule with checks at every step, and refuses to plan when the campaign isn't ready.

## Why this exists

Scaling decisions are usually made in a sentence on a call ("let's push it to $1k a day") and carried out in one click. There is no written schedule, no stop rule, and no record of what was supposed to happen. When it goes wrong, nobody can say at which step.

Three questions decide a safe scale, and they are rarely asked together:

1. **Is it ready?** A campaign above its CPA target should be fixed, not fed.
2. **Which method?** Raising the budget (vertical) works while the audience has headroom. When frequency is already high, more budget means the same people more often; duplicating into new audiences (horizontal) is safer.
3. **How fast, and when to stop?** Small steps with a check between each, and a written rule for stepping back.

## What is in here

```
scaling_plan.py          Readiness check, method choice, schedule, stop rules
tests/
  test_scaling.py        Schedule maths, readiness, method choice
docs/
  METHOD.md              Why steps, why these defaults, how to tune
```

No sample file is needed: the inputs are five numbers you already know.

## How it works

| Step | Rule |
| --- | --- |
| Ready? | Current CPA must be at or under target. If not, it stops and says so. |
| Method | Frequency 2.5+: **horizontal**. Increase over 4x: **both**. Otherwise **vertical**. |
| Schedule | Raise by `--step` (default 20%) every `--every` days (default 3) until the target, never overshooting it |
| Stop rules | Step back if 3-day CPA passes 1.3x target; pause between 1x and 1.3x; pause above frequency 3.0; never raise during learning or within 72 hours of a creative change |

## The trap

Following the schedule blindly. The dates are the earliest each step may happen, not appointments. If a check fails, the plan stretches. A plan that reaches $1,000 a day in five weeks instead of four, with CPA intact, has worked.

The second trap: scaling a campaign that is carrying dead ads. Run `kill-hold-scale` first, or the extra budget flows to the losers too.

## Install

Python 3.9+, no packages.

```bash
cd scaling-planner
```

## Use

```bash
python3 scaling_plan.py --current 200 --target 1000 --cpa 24 --target-cpa 30 --frequency 1.8 --start 2027-02-01
python3 scaling_plan.py --current 200 --target 1000 --cpa 24 --target-cpa 30 --step 0.3 --every 2   # faster
python3 scaling_plan.py --current 200 --target 1000 --cpa 34 --target-cpa 30                         # refuses: not ready
python3 scaling_plan.py --current 200 --target 1000 --cpa 24 --target-cpa 30 --json
python3 -m unittest discover tests
```

| Flag | Meaning |
| --- | --- |
| `--current`, `--target` | Daily budget now and goal |
| `--cpa`, `--target-cpa` | Current 7-day CPA and the target |
| `--frequency` | 7-day frequency (default 1.5) |
| `--step`, `--every` | Raise per step and days between steps |
| `--start` | First day of the plan (default today) |

$200 to $1,000 a day comes out as a 27-day plan with 9 checkpoints, using both methods because the increase is 5x.

## Honest limits

- **20% every 3 days is a practitioner habit, not a platform rule.** Some accounts take faster steps fine; some need slower. Watch the first two steps and adjust.
- **It cannot see your auction.** Seasonal pressure (Black Friday, Q4) changes what is safe. Slow down in those weeks.
- **Horizontal scaling needs new audiences or creative.** The tool says when to use it, not which audiences to pick.

## Attribution

Original work; step sizes and frequency thresholds are common practitioner defaults. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
