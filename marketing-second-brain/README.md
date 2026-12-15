# marketing-second-brain

A shared memory for a marketing team, kept current by a scheduled AI agent, so decisions, open questions and feedback stop getting lost between Slack, calls and drafts.

On a busy launch, decisions get made in Slack threads, on calls and in comments on drafts. A week later nobody can say what the current price is, which claims were approved, or why an ad was sent back. New people ask the same questions. AI tools make it worse: each person's assistant works from its own context, so the drafts drift apart and need rework. The team has plenty of information and no single, trusted version of it.

## Why this exists

A team's working knowledge has four parts, and each fails differently:

| Part | How it usually fails |
| --- | --- |
| Facts (offer, prices, claims, dates) | Changed on a call; old version still in three docs |
| Decisions | Made in a thread; nobody can find who decided or when |
| Contradictions | Two sources disagree; whoever writes next picks one at random |
| Feedback | The same note sent back for the fifth time; never becomes a rule |

A shared brain gives each part its own file with strict rules: every line dated and sourced, nothing deleted (old facts are marked superseded), and contradictions recorded rather than resolved by whoever happens to be writing. A scheduled agent reads Slack, meeting recordings and Drive two or three times a day and keeps the files current, so the upkeep doesn't depend on anyone's spare time.

The same files then feed review bots that check every draft against the current facts before a human sees it.

## What is in here

```
brain/                           The template a new brain is created from
  00_README.md                   How the team uses it; decision owners
  01_source-of-truth/            Offer, prices, approved claims, never-say list, audience
  02_rubrics/ad-rubric.md        What good looks like, with tagged rules
  03_feedback-data/              Every reviewer note: date, asset, reviewer, tag, instruction
  04_bots/review-bot.md          Instructions for a draft-review bot
  05_meeting-notes/              One file per day of meetings
  06_updates-log/                One file per day of Slack decisions
  decisions-log.md               Newest first: date, decision, who, source
  open-conflicts.md              Contradictions waiting for a decision owner
prompts/
  daily-update.md                The scheduled agent's instructions (fill the placeholders)
  review-bot.md                  How to set up and measure the review bots
scripts/
  new_brain.py                   Create a brain for a new project from the template
  brain_health.py                Check a brain: gaps, stale conflicts, rules to add
examples/
  northwind-launch/              A filled-in fictional brain to try the scripts on
docs/
  METHOD.md                      The update loop, file rules, ownership, failure modes
```

## How it works

1. **Create** a brain for the project with `new_brain.py`, and fill in the source of truth and decision owners.
2. **Schedule** `prompts/daily-update.md` in an AI tool that can run on a schedule and read Slack, your meeting recorder and Drive (for example Claude's scheduled tasks). It appends new decisions, feedback and conflicts, never deletes, and never resolves a conflict itself.
3. **Review drafts** with bots built from `brain/04_bots/review-bot.md`, which read the current source of truth and rubrics.
4. **Check health** weekly with `brain_health.py`:
   - decisions missing a date, owner or source
   - conflicts open longer than `--max-open-days`
   - feedback tags seen 3+ times with no matching rubric rule (proposed additions)

## The trap

Letting the agent decide. The prompt forbids it from resolving conflicts or changing facts without a dated decision from a named owner, and that rule is what makes the brain trustworthy. If someone edits the prompt to "just pick the most recent version", the brain becomes a confident source of wrong answers.

The second trap is a brain nobody reads. Link it in the channel topic, put "check the source of truth" in the brief template, and point the review bots at it. Its value is in being used, not in being complete.

## Install

Python 3.9+, no packages for the scripts. The agent needs an AI tool that can run scheduled tasks with access to Slack, Drive and your meeting recorder.

```bash
cd marketing-second-brain
```

## Use

```bash
python3 scripts/new_brain.py "Northwind Coffee launch" ./my-brain
python3 scripts/brain_health.py ./my-brain
python3 scripts/brain_health.py examples/northwind-launch --today 2027-01-20 --max-open-days 7
python3 scripts/brain_health.py examples/northwind-launch --today 2027-01-20 --json
```

`brain_health.py` exits with code 1 when there are undated or unowned decisions, or stale conflicts.

On the example brain it finds one decision with no owner, one conflict open 12 days ("Can ads name a competitor?"), and proposes a `price-anchor` rubric rule, because that feedback tag appeared three times with no rule covering it.

## Honest limits

- **The agent is only as good as its access.** Decisions made in DMs or unrecorded calls never reach the brain. Ask the team to post decisions in the project channel.
- **Agents misread sometimes.** That's why every line carries a source link: anyone can check it in one click.
- **It needs an owner.** Someone has to resolve conflicts and approve proposed rubric rules. Without that person the open-conflicts list just grows.
- **Markdown tables are the format.** That keeps the brain readable by people and parseable by scripts, but means no rich formatting.

## Attribution

Original work. The folder idea is inspired by the PARA method from Tiago Forte's *Building a Second Brain*, adapted for a single project. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
