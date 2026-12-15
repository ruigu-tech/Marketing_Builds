# voc-miner

Turn reviews, ad comments and survey answers into themes, objections and real customer quotes you can put in ads.

The best ad copy is usually already written, by customers. It sits in reviews, ad comments, survey answers and support tickets. But it's spread across platforms in the hundreds or thousands, so teams skim a few, remember the loudest, and miss the pattern: the objection that comes up every week, or the exact phrase customers keep using.

## Why this exists

Voice of customer work answers four questions every creative brief needs:

1. **What do people talk about most?** That's what the product means to them.
2. **Where are they unhappy?** That's what to fix, or what to answer before they buy.
3. **What stops them buying?** Objections ("is it worth it?", "can I cancel?") are ready-made ad angles.
4. **How do they say it?** Real phrases ("cheaper than my daily latte") beat anything a copywriter invents.

Reading 200 comments by hand takes an afternoon. This takes a second, and gives the reader a sorted starting point.

## What is in here

```
voc_mine.py              Theme tagging, sentiment, objections, questions, quotes
themes.json              Themes and their keywords (edit for your category)
sample_data/
  comments.csv           18 fictional reviews, ad comments and survey answers
tests/
  test_voc.py            Sentiment (including negation), themes, questions, objections
docs/
  METHOD.md              Tagging rules, sentiment method, how quotes are picked
```

## How it works

| Step | Rule |
| --- | --- |
| Themes | A comment gets every theme whose keywords it contains; none means "other" |
| Sentiment | The star rating if there is one (4 to 5 positive, 1 to 2 negative); otherwise a positive and negative word list, where "not" or "never" before a word flips it ("not bitter" counts as positive) |
| Quotes | Per theme, the first short (25 words or fewer) positive comment to use in ads, and the first negative one to fix |
| Objections | Patterns like "too expensive", "not sure", "worried", "can I cancel", "is it worth", "catch", "but " |
| Questions | Any comment with a question mark becomes an FAQ candidate |

The report ranks themes by mentions, shows the share negative for each, and names the most negative theme with three or more mentions.

## The trap

Treating the counts as statistics. Eighteen comments, or even two hundred from ad comments, are not a representative survey. They show what people say, not how many think it. Use the themes and quotes to write ads and FAQs, and a proper survey to size anything.

And check the quotes before using them in ads: get permission where needed, and never edit a quote's meaning.

## Install

Python 3.9+, no packages.

```bash
cd voc-miner
```

## Use

```bash
python3 voc_mine.py sample_data/comments.csv
python3 voc_mine.py sample_data/comments.csv --themes my_themes.json
python3 voc_mine.py sample_data/comments.csv --json
python3 -m unittest discover tests
```

CSV columns: `source, date, text`, plus an optional `rating` from 1 to 5.

On the 18 sample comments, delivery is the top theme and taste is the most negative (mainly people wanting a darker roast). It finds 5 objections and 4 FAQ questions, including "Can I cancel any time or is there a catch?", a ready-made ad angle.

## Honest limits

- **Word-list sentiment is rough.** Sarcasm, mixed comments ("great coffee, awful delivery") and slang are misread. For large volumes, use this as a first pass and have an AI model or a person check the negative themes.
- **Keyword themes miss synonyms.** Add your customers' words to `themes.json`.
- **English only.**

## Attribution

Original work. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
