# Method

```
headline
  |
  v
words (lower case, keeps $ and %)
  |
  +──> reader focus   you/your vs we/our/brand-first
  +──> specificity    digits, $, %, per-unit words
  +──> benefit        hits in BENEFIT word set
  +──> clarity        average word length
  +──> length         word count
  +──> hype           hits in HYPE word set (each costs 2 points)
  |
  v
geometric mean of six 1-5 scores  ──>  rescale (score - 1) / 4 x 100
  |
  v
weakest part  ──>  its fix (or "Strong. Test it.")
```

## Scoring rules

| Part | 5 | 4 | 3 | 2 | 1 |
| --- | --- | --- | --- | --- | --- |
| Reader focus | "you" and no self-reference | "you" with self-reference | neither | self-reference only | n/a |
| Specificity | 3+ concrete markers | 2 | 1 | 0 | n/a |
| Benefit | 3+ benefit words | 2 | 1 | 0 | n/a |
| Clarity | Average word length 5 or less | 6 or less | 7 or less | over 7 | n/a |
| Length | 5 to 12 words | 3 to 15 | n/a | anything else | n/a |
| Hype | none | n/a | 1 hype word | n/a | 2+ hype words |

## Why a geometric mean

| Headline profile | Average of parts | Geometric mean |
| --- | --- | --- |
| All parts 4 | 4.0 | 4.0 |
| Five parts 5, hype 1 | 4.33 | 3.82 |
| Five parts 5, reader focus 2 | 4.5 | 4.29 |

A geometric mean punishes one very weak part more than an average does. A headline full of hype words shouldn't make the shortlist just because it's short and specific.

## Tuning

- Add category outcome words to `BENEFIT` (for software: "automate", "minutes", "hours").
- Add the words your brand overuses to `HYPE`.
- Change the length band for your channel (search headlines are shorter; email subject lines run 4 to 9 words).

## Running it properly

1. Generate widely: 30 to 50 lines from people and AI.
2. Score them and keep the top 10.
3. Read the top 10 out loud; drop any that sound like keyword lists.
4. Test the best 3 to 5 against your current control.
