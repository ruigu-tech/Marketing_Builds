# Weekly Outcomes Report

A Friday report that shows what shipped, what slipped, and what has been slipping too long.

## The problem

Teams plan well and lose the last mile. An item slips a week, then two. Nobody escalates, because the weekly plan is a list, not a tracked backlog with an owner and an age per item. By the time anyone notices, the work that mattered most (often the unglamorous retention or tracking fix) is a month late.

## Who it's for

Project managers, account leads and team leads running weekly planning.

## What it does

From a task export it reports:

- **Follow-through:** done ÷ committed, for the team and per owner
- **shipped** this week
- **slipped:** committed and not done, with how many weeks each has carried over and its age
- **blocked** items, and who they're waiting on
- **past due** items, with days late
- **escalations:** anything open longer than `--escalate-days` (14 by default)

## Result

In the sample week, the team shipped 4 items, but follow-through was 40%. Two client-dependent items had carried over for two weeks, and three items needed escalating. Seeing that in black and white on a Friday is what stops a quiet slide.

## How to run it

```bash
python weekly_outcomes.py sample_data/tasks.csv --week 2027-01-11 --escalate-days 14
python -m unittest discover tests
```

CSV columns: `task, owner, status, committed_week, due, done_on, created, blocked_by`. Most project tools (ClickUp, Asana, Linear, a Google Sheet) export these with a little renaming.
