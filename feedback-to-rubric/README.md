# Feedback to Rubric

Turn a reviewer's scattered feedback into a written rubric, then check new drafts against it before they reach the reviewer.

## The problem

A creative lead sends back the same notes every week: "lead with the problem", "show the price per cup", "remove that claim". The notes live in Slack threads and comments, so writers (and their AI tools) never see the pattern and keep making the same mistakes. Every round trip costs the reviewer and the writer time.

## Who it's for

Creative leads, account managers and writers on marketing teams who review ads, emails and landing pages.

## What it does

1. **`rubric_builder.py`** reads a CSV of feedback and tags each comment with a theme (hook, price, claims, CTA, proof, length, tone and more, set in `themes.json`). Once a theme comes up 3 or more times, it becomes a rubric rule, with the reviewer's own comments as examples. Phrases the reviewer asked to remove go on a never-say list. It also reports how many drafts of each type were sent back.
2. **`review_draft.py`** checks a new draft against the rubric. It fails banned phrases, and flags a missing price, proof, CTA or a draft over the word limit. Rules that need judgement are listed for a person, or for Claude with `--llm`.

## Result

On the sample data (25 pieces of feedback on a fictional coffee brand), it finds 4 rules that apply to every asset and 2 banned phrases. The "before" draft fails 4 automatic checks and the rewritten draft passes them all. Target in real use: fewer drafts sent back within three weeks. Track the sent-back rate that `rubric.md` reports each week.

## How to run it

Requires Python 3.9+ and no other packages (`anthropic` only for `--llm`).

```bash
python rubric_builder.py sample_data/feedback.csv --out out
python review_draft.py out/rubric.json sample_data/draft_before.txt --type ad
python review_draft.py out/rubric.json sample_data/draft_after.txt --type ad

# Optional: let Claude judge the rules that need judgement
pip install anthropic
export ANTHROPIC_API_KEY=...
python review_draft.py out/rubric.json sample_data/draft_before.txt --type ad --llm

# Tests
python -m unittest discover tests
```

## Use your own feedback

Export feedback to a CSV with these columns:

| Column | Example |
| --- | --- |
| date | 2027-01-04 |
| asset_type | ad, email or landing_page |
| asset_id | AD-01 |
| reviewer | Maya |
| verdict | sent_back or approved |
| comment | Lead with the problem, not our name. |

Edit `themes.json` to add your team's own themes and keywords. If `rubric.md` reports comments that match no theme, that is where to add keywords.
