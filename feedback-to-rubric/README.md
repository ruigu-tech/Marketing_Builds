# feedback-to-rubric

Turn a reviewer's scattered feedback into a written rubric, then check every new draft against it before it reaches the reviewer.

A creative lead sends back the same notes every week: "lead with the problem", "show the price per cup", "remove that claim". The notes live in Slack threads and doc comments, so writers, and the AI tools they draft with, never see the pattern and keep making the same mistakes. Each round trip costs the reviewer and the writer time, and the reviewer's standards stay in their head.

## Why this exists

Feedback is data. Logged consistently, it shows which issues come up again and again. Those are the rules that belong in a rubric, and the checks that should run before a human looks at a draft. This tool does that in two steps:

1. **Learn:** read the feedback log and find themes that recur three or more times. Those become rules, with the reviewer's own comments as examples. Phrases the reviewer asked to remove become a never-say list.
2. **Check:** run each new draft against the rubric. Banned phrases fail outright. Rules with a mechanical check (price shown, proof present, CTA present, word limit) pass or fail automatically. The rest are listed for a person to judge, or for Claude to judge with `--llm`.

## What is in here

```
rubric_builder.py        Feedback CSV to rubric.md and rubric.json
review_draft.py          Draft to pass / fix / fail / judge, per rule
themes.json              Themes, keywords, rule text and automatic checks (editable)
sample_data/
  feedback.csv           25 pieces of fictional reviewer feedback
  draft_before.txt       A draft that breaks the rubric
  draft_after.txt        The rewrite that passes
tests/
  test_rubric.py         Tagging, never-say extraction, thresholds, sent-back rate, review
docs/
  METHOD.md              How themes become rules, the check types, how to log feedback
```

## How it works

| Step | What happens |
| --- | --- |
| Tag | Each sent-back comment is tagged with every theme whose keywords it contains |
| Count | Per asset type (ad, email, landing page), and across all assets |
| Promote | A theme with 3+ comments (`--min-count`) becomes a rule; the rest go on a watch list |
| Examples | The two clearest comments (fewest other themes) are kept as examples |
| Never-say | Phrases inside "Remove ..." or "Don't say ..." comments are extracted |
| Review | Never-say first, then each rule: automatic check if it has one, otherwise "judge" |

It also reports each asset type's **sent-back rate**, the number to watch as the rubric starts working.

## The trap

Writing to the checker. A draft can pass every automatic check (it has a price, a CTA, a quote) and still be dull. The automatic checks catch the repeated, mechanical mistakes; the "judge" rules and the human reviewer are still where quality is decided.

And keep logging feedback. A rubric built once goes stale. New notes should keep flowing into the CSV (the `marketing-second-brain` daily job does this) so new patterns become rules.

## Install

Python 3.9+, no packages. Optional: `pip install anthropic` and set `ANTHROPIC_API_KEY` for `--llm`.

```bash
cd feedback-to-rubric
```

## Use

```bash
python3 rubric_builder.py sample_data/feedback.csv --out out
python3 rubric_builder.py sample_data/feedback.csv --out out --min-count 2 --themes my_themes.json

python3 review_draft.py out/rubric.json sample_data/draft_before.txt --type ad
python3 review_draft.py out/rubric.json sample_data/draft_after.txt --type ad
python3 review_draft.py out/rubric.json sample_data/draft_before.txt --type ad --json
python3 review_draft.py out/rubric.json sample_data/draft_before.txt --type ad --llm   # Claude judges the rest

python3 -m unittest discover tests
```

Feedback CSV columns: `date, asset_type, asset_id, reviewer, verdict, comment`, with `verdict` set to `sent_back` or `approved`.

On the sample, it finds 4 rules for every asset (price, hook, claims, CTA) and 2 never-say phrases. The "before" draft fails 4 automatic checks; the rewrite passes them all. `review_draft.py` exits with code 1 when any check fails, so it can gate a workflow.

## Honest limits

- **Keyword tagging is blunt.** "Price feels abstract" is tagged price; a comment with no keywords is untagged, and the report counts those so you can add keywords.
- **Only three automatic check types:** a pattern, any-of a word list, and a maximum word count. Everything else needs judgement.
- **`--llm` sends the draft and rubric to Anthropic's API.** Don't use it on confidential client copy without permission.

## Attribution

Original work. Optional use of the Anthropic API. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
