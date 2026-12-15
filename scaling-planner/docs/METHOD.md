# Method

```
inputs: current budget, target budget, CPA, target CPA, frequency
  |
  v
ready?  CPA <= target CPA  ──no──> "fix efficiency first" (no plan)
  | yes
  v
method:  frequency >= 2.5  ──> horizontal
         target / current > 4 ──> both
         otherwise ──> vertical
  |
  v
schedule: budget x (1 + step) every N days, capped at target
  |
  v
stop rules attached to every step
```

## Why it is built this way

**Refuse before planning.** The most common scaling mistake is scaling a campaign that isn't profitable yet. Making "not ready" an explicit output stops the conversation from skipping that question.

**Multiplicative steps.** +20% from $200 is $40; from $800 it is $160. Percentage steps keep each change proportionate to what the campaign is already doing.

**Cap at the target.** The last step lands exactly on the goal, so the plan never recommends more than was asked for.

**Stop rules are part of the plan.** A schedule without them turns into a series of clicks. Writing "step back above 1.3x CPA" next to every date makes the check the default.

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `plan()` readiness | Whether to plan at all | How to fix efficiency |
| `choose_method()` | Vertical, horizontal or both | Which audiences to add |
| `schedule()` | Dates and budgets | Whether a step's check passed |
| Stop rules | When to pause or step back | Why CPA rose |

## Tuning

| Situation | Suggested change |
| --- | --- |
| Large, stable campaign with history | `--step 0.3 --every 2` |
| New campaign just out of learning | `--step 0.15 --every 4` |
| Retargeting | Lower the horizontal trigger; frequency runs high by design |
| Q4 and sale periods | Slower steps; check daily |

## Running it properly

1. Run `kill-hold-scale` first; cut dead ads.
2. Generate the plan and paste it into the campaign's notes or channel.
3. On each date, check 3-day CPA and 7-day frequency against the stop rules before raising.
4. If a check fails, hold three days and check again; step back if it fails twice.
5. Record the actual dates and budgets next to the plan, so the next scale on this account can use real numbers.
