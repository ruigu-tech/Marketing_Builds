# headline-scorer

Cut a long list of headlines down to the few worth paying to test.

A brainstorm, or an AI tool, produces 50 headlines. Testing all of them costs money and weeks. Picking by gut favours whoever is loudest in the room, and some lines always slip through: brand-first, hype-heavy ones like "a revolutionary premium coffee experience", which rarely stop a scrolling reader. A quick, consistent first pass removes the obvious losers so the test budget goes to real contenders.

## Why this exists

The headlines that stop people share a few visible traits: they're about the reader, not the brand; they're specific (a number, a price, a time); they promise an outcome; they use plain words; they're short; and they don't lean on hype. None of that needs a model to check. Word lists and counting get most of the way, instantly and the same way every time.

The score uses a **geometric mean**, not an average. An average lets one strong trait hide a fatal flaw: a punchy, specific line that's all about the brand would still score well. With a geometric mean, a 1 out of 5 on any part drags the whole score down, which matches how readers react.

## What is in here

```
headline_score.py        Six part-scores, geometric mean, single best fix per headline
sample_data/
  headlines.txt          8 fictional coffee headlines, from strong to weak
tests/
  test_headline.py       Reader-first beats hype, hype fix suggested, score range
docs/
  METHOD.md              Each part's scoring rule, word lists, why a geometric mean
```

## How it works

Each headline is scored 1 to 5 on six parts:

| Part | Scores high when | Scores low when |
| --- | --- | --- |
| Reader focus | "you" or "your" and no "we" | "we" or "our", or it opens with the brand name |
| Specificity | Numbers, $, %, per-unit words | No concrete detail |
| Benefit | Outcome words: save, fresh, never, under, skip | No stated gain or avoided pain |
| Clarity | Short average word length | Long, abstract words |
| Length | 5 to 12 words | Under 3 or over 15 |
| Hype | No hype words | "revolutionary", "ultimate", "elevate", "journey" |

Overall score = the geometric mean of the six, rescaled to 0 to 100. Each headline gets the fix for its weakest part, or "Strong. Test it." when it is already strong.

## The trap

Treating the score as a prediction of results. It ranks headlines on traits that usually help; it can't know your audience, your offer or the creative next to the words. Use it to shortlist 5 from 50, then test those 5 (`ab-test-calculator`).

And don't let writers write to the word lists. "Save fresh coffee under $1 every day" scores well and reads like a keyword list. If a line scores high and sounds wrong out loud, trust your ear.

## Install

Python 3.9+, no packages.

```bash
cd headline-scorer
```

## Use

```bash
python3 headline_score.py sample_data/headlines.txt
python3 headline_score.py sample_data/headlines.txt --brand Northwind     # mark down brand-first lines
python3 headline_score.py sample_data/headlines.txt --json
pbpaste | python3 headline_score.py -                                      # from the clipboard (Mac)
python3 -m unittest discover tests
```

One headline per line. On the sample, the three concrete, reader-first lines ("Your morning coffee for under $1 a cup") score 86 to 90; the brand-first hype line scores 27.

## Honest limits

- **English only.** The word lists are English.
- **Word lists, not meaning.** It can't tell a clever line from a clumsy one with the same words. It catches the obvious half.
- **Category words vary.** "Fresh" is a benefit for coffee and meaningless for software. Edit the `BENEFIT` and `HYPE` sets for your category.

## Attribution

Original work; geometric-mean scoring is a standard method. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
