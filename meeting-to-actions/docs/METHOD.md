# Method

```
transcript (file or stdin)
  |
  v
lines matching  [hh:mm] Speaker: text
  |
  v
split into sentences
  |
  +── ask pattern?         ──> owner = named person, else "Unassigned"
  +── commitment pattern?  ──> owner = speaker
  +── decision pattern (4+ words)? ──> decision, said by speaker
  |
  v
due date from the sentence, relative to --date
  |
  v
Slack follow-up (decisions, actions by owner, gaps count)  |  CSV  |  JSON
```

## Patterns

| Kind | Matches | Owner |
| --- | --- | --- |
| Ask | "Name, can you ...", "can you ...", "could you ...", "please ...", "would you ..." | Named person, or Unassigned |
| Commitment | "I'll", "I will", "I can take", "I'm going to", "let me", "action item" | Speaker |
| Decision | "we decided", "let's go with", "agreed", "we'll go with", "decision is" | Recorded, not owned |

Asks are checked before commitments, so "Leo, can you ... I'll send you the file" goes to Leo, not the speaker.

## Due date rules

| Phrase | Becomes |
| --- | --- |
| today, EOD, end of day | Meeting date |
| tomorrow | Meeting date + 1 |
| Monday ... Sunday | The next such day (a week ahead if it's today's name) |
| end of week, EOW | That week's Friday |
| next week | Next Monday |
| 2027-01-15 | That date |

## Why rules, not AI

| | Rules | AI model |
| --- | --- | --- |
| Speed | Instant | Seconds |
| Cost | Free | Per call |
| Privacy | Nothing leaves your machine | Transcript sent to a provider |
| Predictable | Same input, same output | Can vary |
| Recall | Catches the explicit patterns | Catches indirect asks too |

For client calls with sensitive content, rules are the safer default. For internal calls, a model can add the indirect asks; run both and merge.

## Running it properly

1. Export the transcript right after the call.
2. Run it with the meeting date.
3. Read, correct, and post the follow-up in the project channel within 30 minutes.
4. Ask owners to fill any "unassigned" or undated items in the thread.
5. Import the CSV into the project board, or let `weekly-outcomes-report` pick the tasks up from there.
