# Method

```
comments.csv  (source, date, text, rating?)
  |
  v
for each comment:
   themes     = every theme in themes.json whose keyword appears   (else "other")
   sentiment  = rating if given, else word lists with negation
   question?  = contains "?"
   objection? = matches the objection pattern
  |
  v
per theme: mentions, share, % negative, short positive quote, short negative quote
  |
  v
report: themes by mentions, most negative theme, objections, FAQ questions
```

## Sentiment, step by step

1. If there's a rating: 4 to 5 is positive, 1 to 2 negative, 3 neutral.
2. Otherwise, go through the words. A positive word adds 1, a negative word subtracts 1.
3. If the word before is a negator (not, no, never, isn't, didn't, ...), the sign flips: "not bitter" adds 1.
4. Above 0 is positive, below 0 negative, 0 neutral.

It's simple on purpose: anyone can read the word lists and see why a comment was marked negative.

## How quotes are picked

- Only comments of 25 words or fewer, so they fit in an ad or on a product page.
- The first positive one per theme becomes "quote to use"; the first negative one becomes "complaint to fix".
- Put the most useful comments first in your file if you want them picked.

## Writing a theme file

```json
{
  "price and value": ["price", "expensive", "worth", "per cup", "value"],
  "delivery": ["delivery", "shipping", "arrived", "late", "courier"]
}
```

Use the words customers use, not internal terms. Read 20 raw comments before writing the file.

## Running it properly

1. Export the last 90 days of reviews, ad comments and survey answers into one CSV.
2. Run it, read the most negative theme's comments in full, and decide whether to fix it or answer it.
3. Turn the top objections into ad angles and the questions into an FAQ.
4. Put the best short quotes into the next creative brief, with the source noted.
