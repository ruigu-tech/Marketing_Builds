# Method

```
tasks.csv (task, owner, status, committed_week, due, done_on, created, blocked_by)
  |
  v
for the week Monday..Sunday:
   counts toward follow-through?  committed this week, or earlier and still open, or done this week
   done this week?                done_on inside the week
   slipped?                       open and committed on or before this week  ──> weeks carried = (week - committed) / 7
   blocked?                       status = blocked
   past due?                      open and due on or before Sunday
   escalate?                      open and age (Sunday - created) > escalate days
  |
  v
follow-through = done / committed   (team and per owner)
  |
  v
report: escalations first, then shipped, slipped, blocked, past due, by owner
```

## Why escalations come first

The report is read on Friday in a few minutes. The section that needs action from someone outside the team, usually a lead or the client, goes at the top, so it's read even if nothing else is.

## Why age, not just due date

Due dates move. Every time an item is replanned, its due date is pushed and it stops looking late. Age (days since the item was created) can't be pushed, so it's the honest measure of how long something has really been open.

## Mapping exports

| Field | ClickUp | Asana | Google Sheet |
| --- | --- | --- | --- |
| task | Task name | Name | Your task column |
| owner | Assignee | Assignee | Owner column |
| status | Status (map to the four values) | Section or custom field | Status column |
| committed_week | Custom field or sprint start | Custom field | Week column |
| due | Due date | Due date | Due column |
| done_on | Date closed | Completed at | Done column |
| created | Date created | Created at | Created column |
| blocked_by | Custom field or blocking task | Custom field | Notes column |

## Running it properly

1. On Monday, set `committed_week` on everything planned for the week.
2. Ask everyone to update statuses by Thursday evening.
3. Run the report Friday morning and post it in the team channel.
4. Spend the first 5 minutes of the Friday call on escalations: who unblocks each one, and by when.
5. Plan next week with the slipped list in view; carry over less than you finished.
