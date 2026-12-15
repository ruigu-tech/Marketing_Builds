# Marketing Second Brain

A shared memory for a marketing team, kept up to date by a scheduled AI agent.

## The problem

On a busy launch, decisions get made in Slack threads, on calls and in comments on drafts. A week later nobody can say what the current offer is, which claims legal approved, or why an ad was sent back. New people ask the same questions. AI tools make it worse: each person's assistant works from its own context, so the drafts drift apart and need rework.

## Who it's for

Marketing teams and agencies of 5 to 30 people running a launch or an account, who already use Slack, a meeting recorder and Google Drive.

## What it is

A plain-Markdown folder (the "brain") plus two prompts:

- **The brain** holds the source of truth (offer, prices, claims, dates), a decisions log, an open-conflicts list, feedback logs and review rubrics. Every line carries a date and a source.
- **The daily update prompt** runs on a schedule (for example, three times a day). It reads the last 18 hours of Slack, meeting notes and Drive, then appends new decisions, feedback and conflicts. It never deletes: old facts are marked `SUPERSEDED (date, source)`.
- **The review bot prompt** checks a draft (ad, email, landing page) against the source of truth and the rubrics before a human sees it.
- **`brain_health.py`** checks the brain itself: undated or unsourced decisions, conflicts left open too long, and feedback patterns that should become rubric rules.

```
brain/
  00_README.md               how the team uses the brain
  01_source-of-truth/        the facts everyone writes from
  02_rubrics/                what "good" looks like, per asset type
  03_feedback-data/          every piece of reviewer feedback, logged
  04_bots/                   review bot instructions
  05_meeting-notes/          one file per day of meetings
  06_updates-log/            one file per day of Slack decisions
  decisions-log.md           newest first
  open-conflicts.md          contradictions waiting for a decision
```

## Result

The first version ran on a 15-person agency team during a product relaunch. Over about four weeks it tracked more than 100 open questions and contradictions, so none of them were decided twice or lost. It also gave the review bots one shared set of facts to check drafts against.

## How to run it

Requires Python 3.9+ and no other packages.

```bash
# 1. Create a brain for your project
python scripts/new_brain.py "Northwind Coffee launch" ./my-brain

# 2. Check its health at any time
python scripts/brain_health.py ./my-brain

# 3. Try it on the filled-in example
python scripts/brain_health.py examples/northwind-launch --max-open-days 7
```

Then schedule the agent:

1. Put the brain in a shared Drive folder, or a Claude Project, that the whole team can read.
2. Copy `prompts/daily-update.md` into a scheduled task in your AI tool (Claude scheduled tasks, or any agent runner with Slack, Drive and meeting-recorder access). Replace the `{{placeholders}}`.
3. Give each review bot `prompts/review-bot.md` plus the matching rubric.

## Rules that keep it trustworthy

- Nothing is deleted. Replaced facts are marked `SUPERSEDED`.
- Every line has a date and a source link.
- The agent never decides a conflict. It records both versions and waits for a named owner.
- Only named decision-makers can change the source of truth.
