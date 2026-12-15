# weekly-outcomes-report

A Friday report that shows what shipped, what slipped, and what has been slipping too long, with follow-through per person.

Teams usually plan well and lose the last mile. An item slips a week, then two. Nobody escalates, because the weekly plan is a list, not a tracked backlog with an owner and an age for each item. By the time anyone notices, the work that mattered most, often an unglamorous retention or tracking fix, is a month late, and the client is the one who points it out.

## Why this exists

A weekly plan answers "what will we do?". It rarely answers three follow-up questions:

1. **Did we do it?** Follow-through, meaning done ÷ committed, per person and for the team.
2. **What keeps slipping?** An item carried over for three weeks is a different problem from one that slipped once.
3. **What's stuck on someone else?** Blocked items with no named blocker never get unblocked.

This report adds an age to every open item, counts how many weeks each has carried over, and escalates anything open longer than a set number of days, whether or not anyone remembered to raise it.

## What is in here

```
weekly_outcomes.py       Weekly report: shipped, slipped, blocked, overdue, escalations, follow-through
sample_data/
  tasks.csv              10 fictional tasks across 4 people, with planted slips and blocks
tests/
  test_weekly.py         Counts, follow-through, carry-over weeks, escalation
docs/
  METHOD.md              Definitions, follow-through maths, escalation rule, export mapping
```

## How it works

| Section | Rule |
| --- | --- |
| Follow-through | Items committed for this week (or earlier and still open) that were done this week ÷ all of them |
| Escalate | Open and created more than `--escalate-days` ago (default 14) |
| Shipped | `done_on` falls in this week |
| Slipped | Not done, committed this week or earlier; shows weeks carried over and age |
| Blocked | Status blocked, with `blocked_by` |
| Past due | Not done, due date this week or earlier; shows days late |
| By owner | Committed, done and rate per person, lowest first |

## The trap

Using follow-through to judge people. A low rate often means the person was given blocked or client-dependent work, or was overloaded. The report shows where work gets stuck; the conversation about why belongs in a one-to-one, not a team channel.

And don't let escalation become noise. If ten items escalate every week, the problem is planning, not follow-through: commit to less.

## Install

Python 3.9+, no packages.

```bash
cd weekly-outcomes-report
```

## Use

```bash
python3 weekly_outcomes.py sample_data/tasks.csv --week 2027-01-11
python3 weekly_outcomes.py sample_data/tasks.csv --week 2027-01-11 --escalate-days 7
python3 weekly_outcomes.py sample_data/tasks.csv --week 2027-01-11 --json
python3 -m unittest discover tests
```

CSV columns: `task, owner, status, committed_week, due, done_on, created, blocked_by`. `status` is one of todo, in progress, blocked or done; `committed_week` is the Monday of the week it was planned for.

In the sample week the team shipped 4 items, but follow-through was 40%. Two items had carried over for two weeks (one of them waiting on client approval), and three items needed escalating.

## Honest limits

- **Garbage in, garbage out.** If people don't update statuses, the report is wrong. Ten minutes of board grooming on Thursday fixes most of it.
- **Every item weighs the same.** A one-hour task and a two-week project each count as one. Split big items into weekly deliverables.
- **`committed_week` must be set** when an item is planned, or it won't count in follow-through.

## Attribution

Original work. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
