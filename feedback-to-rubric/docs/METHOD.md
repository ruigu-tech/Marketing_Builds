# Method

```
feedback.csv (every reviewer note)
  |
  v
sent-back comments only  ──>  tag with themes.json keywords  ──>  untagged count
  |
  v
count per theme, per asset type and overall
  |
  +── 3+ comments ──> RULE  (rule text from themes.json, 2 clearest examples, optional check)
  +── fewer        ──> watch list
  |
"Remove "X"" / "Don't say "X""  ──>  never-say list
  |
  v
rubric.md (people)   +   rubric.json (review_draft.py)

draft  ──>  never-say? FAIL  ──>  each rule: check? PASS / FIX  :  JUDGE  ──>  (--llm: Claude judges)
```

## Why it is built this way

**A threshold before a rule.** One comment is an opinion; three on the same theme is a standard. The threshold stops one-off notes from cluttering the rubric, and the watch list shows what is close.

**Examples from the reviewer's own words.** A rule like "make the price concrete" is easier to apply next to "Show the per cup price again, $24 a month means nothing on its own". The clearest examples (comments about one theme only) are chosen first.

**Two outputs.** `rubric.md` is for people to read and agree; `rubric.json` is for the checker. Both come from the same data, so they can't drift apart.

**Judge, don't guess.** Rules like "open with the reader's problem" can't be checked with a pattern without many false results. The tool says "judge" rather than pretending.

## Check types

| Type | Example in `themes.json` | Passes when |
| --- | --- | --- |
| `regex` | `\$\d|per (cup|day|month)` | The pattern appears |
| `any_of` | `["shop", "start", "subscribe"]` | Any listed word appears |
| `max_words` | `90` | The draft is at or under the limit |

## Logging feedback well

| Field | Good | Weak |
| --- | --- | --- |
| comment | "Lead with the 7am problem, not our name." | "Not great, redo" |
| verdict | `sent_back` or `approved` (log approvals too) | Only logging rejections |
| asset_type | One of a fixed list | Free text |

Logging approvals gives the sent-back rate, which is how you know the rubric is working.

## Running it properly

1. Log every review for two to three weeks (or let `marketing-second-brain` do it).
2. Build the rubric; review it with the reviewer and remove anything they disagree with.
3. Writers run `review_draft.py` before tagging the reviewer; only drafts with no FAIL or FIX go forward.
4. Rebuild the rubric every two weeks and watch the sent-back rate fall.
