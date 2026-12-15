# meeting-to-actions

Turn a meeting transcript into a follow-up with tasks, owners, due dates and decisions, ready to post in Slack.

Every call ends with "great, I'll send a recap". Then the recap is late, vague or missing. "I'll look into it" never becomes a task, nobody remembers who agreed to what, and the same item comes up at the next standup. Meeting recorders write good summaries, but a summary isn't a task list: it rarely says who owns what and by when, and it never points out what's missing an owner.

## Why this exists

The useful part of a meeting is a short list: decisions, and actions with an owner and a date. In speech those almost always follow a few patterns:

- **Commitments:** "I'll check the payment options today." The speaker owns it.
- **Asks:** "Priya, can you pull the weekend numbers by Wednesday?" The named person owns it.
- **Decisions:** "We decided to keep the $24 price."

Patterns can be matched without an AI model. That makes the tool instant, free, private (nothing leaves your machine) and predictable. And it does one thing summaries don't: it counts the actions with no owner or date, and asks the team to fill those gaps in the thread.

## What is in here

```
meeting_actions.py       Transcript parser, owner and date rules, Slack follow-up, CSV export
sample_data/
  standup.txt            A fictional 7-minute standup transcript
tests/
  test_meeting.py        Date parsing, owners from commitments and asks, decisions, sample
docs/
  METHOD.md              Every pattern, date rules, transcript formats
```

## How it works

1. Read lines shaped like `Speaker: what they said` (an optional `[09:01]` timestamp is fine).
2. Split each line into sentences.
3. For each sentence:
   - an **ask** ("can you", "could you", "please", optionally after a name) is owned by the named person, or marked unassigned
   - a **commitment** ("I'll", "I will", "let me", "I'm going to", "action item") is owned by the speaker
   - a **decision** ("we decided", "let's go with", "agreed", 4+ words) is recorded with who said it
4. **Due dates:** today, EOD, tomorrow, a weekday name (the next one), end of week, next week, or an ISO date. Worked out from `--date`.
5. Write a Slack-formatted follow-up, sorted by owner, ending with how many actions lack an owner or a date.

## The trap

Posting it without reading it. The patterns catch most actions and some false ones ("I'll be honest..." isn't a task). Read the list, delete anything wrong, add anything missed, then post. It takes 30 seconds, against 10 minutes to write from scratch.

And "unassigned" is a feature. Don't quietly assign those yourself. Post them, so the room decides who owns them.

## Install

Python 3.9+, no packages.

```bash
cd meeting-to-actions
```

## Use

```bash
python3 meeting_actions.py sample_data/standup.txt --date 2027-01-11 --title "Monday standup"
python3 meeting_actions.py sample_data/standup.txt --date 2027-01-11 --csv tasks.csv     # also a task CSV
python3 meeting_actions.py sample_data/standup.txt --date 2027-01-11 --json
pbpaste | python3 meeting_actions.py - --date 2027-01-11                                 # from the clipboard
python3 -m unittest discover tests
```

Most transcript exports work once saved as plain text with one speaker turn per line (Fathom, Zoom, Google Meet and Otter all can).

The sample 7-minute standup gives 2 decisions and 6 actions, 3 of them dated, and flags 1 with no owner.

## Honest limits

- **English patterns only.**
- **"It" stays "it".** "I'll approve it after this call" becomes a task with an unclear object. Edit before posting.
- **Pronouns and indirect asks are missed:** "Someone should look at the checkout" has no pattern to catch.
- **Transcription errors pass through.** A misheard name becomes a wrong owner.

## Attribution

Original work. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
