# Method

```
ad-level export
  |
  v
per ad: spend, purchases, revenue, days live  ──>  CPA, ROAS
  |
  v
rule 1  too early?  ──yes──> TOO EARLY
  | no
rule 2  2x CPA, no sale?  ──yes──> CUT
  | no
rule 3  CPA > 1.5x target after 3x spend?  ──yes──> CUT
  | no
rule 4  CPA <= target, ROAS >= target, 3+ sales?  ──yes──> SCALE
  | no
HOLD
```

## Why it is built this way

**Ordered rules, first match wins.** Every ad gets exactly one verdict and one reason, and anyone can trace why by reading the rules top to bottom.

**Everything scaled to target CPA.** It makes the rules portable across accounts and budgets, and it makes the conversation easy: "this ad has had two of our CPAs and sold nothing".

**"Too early" comes first.** It protects new ads from the other rules. Without it, a $35 ad with no sale on day one would be cut by rule 2 on a $15 CPA account.

**Scale needs three sales.** One or two cheap purchases are often luck. Three at or under target is a pattern worth backing.

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `decide()` | One verdict and one reason per ad | Budget amounts |
| `run()` | Order: cuts, scales, holds, too early; biggest spend first | Which ads are tests |
| `report()` | Counts and spend on ads to cut | Anything in the ad platform |

## Tuning

The multipliers are in `decide()`. Common adjustments:

| Situation | Change |
| --- | --- |
| High-AOV product with long consideration | Raise the no-sale cut from 2x to 3x CPA |
| Very small budgets | Raise "too early" to 5 days |
| Strong retargeting audiences | Require 5 sales before Scale |
| Lead generation | Use leads as purchases; lead value as revenue |

## Running it properly

1. Export the ad level for the last 7 days (14 for small budgets).
2. Run it twice a week, the same days each week.
3. Cut what it says to cut, unless the ad is a marked learning test.
4. Send Scale candidates to `scaling-planner`.
5. Look at Hold ads again next run; do not touch them in between.
