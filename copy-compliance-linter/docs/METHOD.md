# Method

```
files or stdin
  |
  v
for each line (skip lines containing "compliance-ignore"):
   for each rule in rules.json:
      every regex match  ──>  hit {line, matched words, category, risk, why, instead}
  |
  v
sort by risk (high, medium, low), then line number
  |
  v
table or JSON   +   exit code (1 on high risk; 1 on any hit with --strict)
```

## Rule format

```json
{
  "category": "health claim",
  "severity": "high",
  "pattern": "\\b(cures?|treats?|prevents?)\\b",
  "why": "Disease and treatment claims need clinical evidence ...",
  "instead": "Describe the experience or ingredient ..."
}
```

- `pattern` is a case-insensitive regular expression. Use `\\b` word boundaries so "treat" doesn't match "treaty".
- `severity` sets sort order and exit codes.
- `why` and `instead` are what the writer reads, so write them for a writer, not a lawyer.

## Risk levels

| Level | Meaning | Examples |
| --- | --- | --- |
| high | Likely to be rejected, restricted or unlawful without evidence | Disease claims, personal attributes, income promises |
| medium | Needs proof if challenged | Superlatives, absolutes, certification words |
| low | Fine if true; risky if not | Urgency and scarcity |

## Adding a client's rules

1. Copy `rules.json` to `client_rules.json`.
2. Add the client's banned phrases as rules with severity `high`, with the reason the client gave.
3. Add approved claims nowhere: if a claim is approved, mark the line `compliance-ignore` with a reference to the approval.
4. Run with `--rules client_rules.json`.

## Running it properly

1. Writers run it before sending copy for review.
2. Any high-risk hit is fixed before review. Medium hits need either a source or a rewrite.
3. In automated pipelines, use `--strict` for regulated categories.
4. Review `rules.json` every quarter, and whenever a platform rejects an ad for a reason the linter missed.
