# Meeting to Actions

Turn a meeting transcript into a follow-up with tasks, owners, due dates and decisions, ready to post in Slack.

## The problem

Every call ends with "great, I'll send a recap". Then the recap is late, vague or missing. "I'll look into it" never becomes a task, nobody knows who agreed to what, and the same item comes up at the next standup. Meeting recorders write summaries, but they rarely turn into tasks with an owner and a date.

## Who it's for

Project managers, account managers and anyone who runs standups or client calls.

## What it does

Reads any transcript with `Speaker: text` lines (Fathom, Zoom, Meet and Otter exports all work) and finds:

- **Commitments:** "I'll...", "let me...", "action item". The speaker owns these.
- **Asks:** "Priya, can you...". The named person owns these; unnamed asks are marked unassigned.
- **Due dates:** today, tomorrow, weekday names, end of week, next week, ISO dates.
- **Decisions:** "we decided", "let's go with", "agreed".

It writes a Slack-formatted follow-up that ends by counting the actions missing an owner or a date, so the gaps get filled in the thread. With `--csv`, it also writes a task list to import into ClickUp, Asana or a sheet.

## Result

The sample 7-minute standup gives 2 decisions and 6 actions, 3 with dates, and flags 1 without an owner. Rules rather than AI make it instant, free and predictable. Read it over before you post it.

## How to run it

```bash
python meeting_actions.py sample_data/standup.txt --date 2027-01-11 --title "Monday standup" --csv tasks.csv
python -m unittest discover tests
```
