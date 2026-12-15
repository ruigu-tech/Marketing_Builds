# Method

```
Slack channels      meeting recordings      Drive notes
       \                   |                    /
        v                  v                   v
      scheduled agent (daily-update.md), 2 to 3 times a day, 18-hour lookback
                           |
                           v
      06_updates-log/YYYY-MM-DD.md       05_meeting-notes/YYYY-MM-DD-meetings.md
                           |
                           v
      fold into core files:
         decisions-log.md        new dated rows at the top
         source-of-truth.md      change only on a dated owner decision; mark old SUPERSEDED
         open-conflicts.md       add contradictions with both versions and sources
         03_feedback-data/       append feedback with a one-word tag
                           |
                           v
      review bots read source of truth + rubrics  ──>  check drafts before humans
                           |
                           v
      brain_health.py weekly:  gaps | stale conflicts | proposed rubric rules
                           |
                           v
      owner resolves conflicts, approves rules  ──>  rubric and source of truth improve
```

## File rules

| File | Who writes | Rule |
| --- | --- | --- |
| Source of truth | Agent, only on a dated owner decision | Never delete; mark `SUPERSEDED (date, source)` |
| Decisions log | Agent | Newest first; date, decision, who, source on every row |
| Open conflicts | Agent adds; owner closes | Record both versions; never pick one |
| Feedback logs | Agent | Reviewer's wording kept exact; one tag per note |
| Rubrics | People only | Agent proposes; owner edits |
| Bots | People only | Changed deliberately, not by the daily job |

## Why the agent is restricted

Agents are good at reading and summarising, and unreliable at deciding which of two sources is right. The prompt therefore separates **recording** (agent) from **deciding** (named owner). That separation is why the team can trust the source of truth: every fact in it traces to a person's dated decision.

## Why "nothing is deleted"

A deleted line can't be audited. Marking old facts superseded keeps the history, so when someone asks "why did the price change?", the answer, the date and the source are there.

## Failure modes and fixes

| Failure | Sign | Fix |
| --- | --- | --- |
| Decisions made in DMs | Brain lags reality | Ask for decisions in the project channel |
| Conflicts pile up | `brain_health.py` shows many stale conflicts | Weekly 15-minute conflict review with owners |
| Agent logs noise | Updates log full of chatter | Narrow the channels; tighten "what counts as a decision" in the prompt |
| Nobody reads it | Same questions keep coming | Link it in the channel topic and the brief template; point bots at it |

## Running it properly

1. Create the brain at kickoff; fill the source of truth in the first week.
2. Schedule the update prompt for three times a day in the team's working hours.
3. Set up one review bot per asset type.
4. Every Friday, run `brain_health.py`, resolve stale conflicts with owners, and accept or reject proposed rubric rules.
5. At the end of the project, archive the brain and carry the rubrics into the next one.
