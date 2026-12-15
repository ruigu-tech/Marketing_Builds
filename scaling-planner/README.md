# Scaling Planner

A day-by-day plan for raising a campaign's budget without breaking what's working.

## The problem

A campaign hits its numbers, someone doubles the budget overnight, and results collapse. Platforms need time to adjust, audiences saturate, and nobody wrote down when to stop. Scaling ends up as guesswork.

## Who it's for

Media buyers and founders deciding how fast to grow spend on a winning campaign.

## What it does

- Refuses to plan if the campaign's CPA is already above target. Fix efficiency first.
- Chooses the method: **vertical** (raise the budget), **horizontal** (duplicate into new audiences, when frequency is 2.5+), or **both** (for increases over 4x).
- Builds the schedule: by default +20% every 3 days, a pace most platforms absorb without resetting learning.
- Writes the stop rules: step back if 3-day CPA passes 1.3x target, pause if frequency passes 3.0, and never raise during learning or right after a creative change.

## Result

Taking a campaign from $200 to $1,000 a day comes out as a 27-day plan with 9 checkpoints. That replaces one risky jump with nine small, reversible steps.

## How to run it

```bash
python scaling_plan.py --current 200 --target 1000 --cpa 24 --target-cpa 30 --frequency 1.8 --start 2027-02-01
python scaling_plan.py --current 200 --target 1000 --cpa 24 --target-cpa 30 --step 0.3 --every 2   # faster
python -m unittest discover tests
```
