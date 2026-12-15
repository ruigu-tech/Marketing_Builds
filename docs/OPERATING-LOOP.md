# The operating loop

The tools are most useful chained into a rhythm. Each runs on its own, but the value comes from running the right ones at the right cadence, and feeding one's output into the next decision.

```
DAILY (10 minutes, before standup)
  exports ──> dtc-daily-dashboard ──> "what to do next"
                 |
                 +──> ad-fatigue-scanner ──> refresh or pause flagged ads
                 +──> budget-pacing ──────> adjust daily budgets
  standup ──> meeting-to-actions ──> owners and dates posted in Slack

TWICE A WEEK
  ad-level export ──> kill-hold-scale ──> cut / hold / scale
                         |
                         +── scale ──> scaling-planner ──> stepped budget plan

WEEKLY (Friday)
  task export ─────────> weekly-outcomes-report ──> escalate what slipped
  subscriptions export ─> subscription-churn-monitor ──> alarm if offer stops paying back
  Ad Library export ────> competitor-ad-tracker ──> brief next week's angles
  reviews + comments ───> voc-miner ──> quotes, objections, FAQ
  ad export ────────────> creative-by-angle ──> which angles to brief more of

BEFORE ANY NEW CREATIVE SHIPS
  draft ──> headline-scorer ──> copy-compliance-linter ──> feedback-to-rubric review ──> human reviewer

MONTHLY / AT THE START OF AN ACCOUNT
  client-onboarding-kit ──> audit-kit ──> shopify-cohort-ltv ──> offer-economics ──> mer-planner
  market-sizing (pitch or plan)        ab-test-calculator (before every test)

AT THE END OF AN ENGAGEMENT
  engagement-case-study ──> rules for the next one

UNDERNEATH EVERYTHING
  marketing-second-brain: decisions, conflicts and feedback, kept current by a scheduled agent
  agency-ai-starter-kit: the team's rules for using AI in all of the above
```

## Why this order

**Diagnose before you act.** The dashboard comes first each day because it points to which of the narrower tools matters today. If checkout completion fell, the fatigue scan can wait.

**Decisions before budgets.** `kill-hold-scale` runs before `scaling-planner` because scaling a campaign that is carrying dead ads scales the waste too.

**Economics before spend.** At the start of an account, cohorts and offer economics come before the MER plan, because the MER target depends on what a customer is actually worth. Setting spend targets without them is guessing.

**Checks before reviewers.** Drafts go through the scorer, the compliance linter and the rubric bot before a person sees them, so the reviewer spends time on judgement, not on catching "clinically proven" for the third time this week.

## What each layer owns

| Layer | Owns | Does not own |
| --- | --- | --- |
| Daily checks | Spotting drift early: fatigue, pacing, conversion drops | Strategy, creative direction |
| Twice-weekly decisions | Per-ad budget calls with a written rule | Which angles to test next |
| Weekly reviews | Follow-through, offer health, competitor and customer signals | Day-to-day budget moves |
| Pre-flight checks | Catching known mistakes in copy before review | Whether the idea is good |
| Account set-up | The numbers every later target depends on | Execution |
| Memory (second brain) | What was decided, by whom, and what is still open | Making the decisions |

## Automating it

Every reporting tool prints `--json`, and every input is a CSV or JSON export. That makes the loop easy to automate:

1. A scheduled job (cron, a GitHub Action, or a scheduled AI agent with connectors to your ad platforms, Shopify and Klaviyo) writes the exports to a folder each morning.
2. The same job runs the tools with `--json`.
3. It posts only the changes and alarms to Slack: new fatigue flags, pacing more than 10% off, a churn alarm, an item past its escalation age.

Start with the dashboard and the weekly outcomes report. Add a tool only when the team is acting on the ones already running.
