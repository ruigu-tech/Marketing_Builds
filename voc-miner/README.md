# Voice of Customer Miner

Turn reviews and comments into themes, objections and real quotes you can put in ads.

## The problem

The best ad copy is already written, by customers, in reviews, ad comments and survey answers. But it's spread across platforms in their thousands, so teams skim a few, remember the loudest, and miss the pattern: the objection that comes up every week, or the phrase customers keep using.

## Who it's for

Creative strategists, copywriters, CRO specialists and founders.

## What it does

- Tags every comment with themes from `themes.json` (taste, freshness, price, delivery, subscription, service, brewing).
- Scores sentiment, using the star rating if there is one, or a word list that understands "not bitter".
- For each theme: mentions, share, how negative it is, **a short positive quote to use in ads** and **the complaint to fix**.
- Lists **objections** ("too expensive", "can I cancel?") to answer in ads and on the product page, and **questions** that become your FAQ.

## Result

On 18 sample comments, delivery is the top theme. Taste is the most negative, mainly people who want a darker roast. It also surfaces 5 objections and 4 FAQ questions, including "Can I cancel any time or is there a catch?", which is a ready-made ad angle.

## How to run it

```bash
python voc_mine.py sample_data/comments.csv
python -m unittest discover tests
```

CSV columns: `source, date, text` and optional `rating`. Edit `themes.json` for your category. For thousands of comments or subtler sentiment, run the output through an AI model to check it, and keep this as the fast first pass.
