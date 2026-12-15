# Headline Scorer

Cut a long list of headlines down to the few worth testing.

## The problem

A brainstorm, or an AI tool, produces 50 headlines. Testing them all costs money and weeks. Picking by gut favours whatever the loudest person likes, and brand-first, hype-heavy lines slip through ("a revolutionary premium experience") even though they rarely stop a scrolling reader.

## Who it's for

Copywriters, creative strategists and media buyers choosing which headlines to put budget behind.

## What it does

Scores each headline 1 to 5 on six things:

- **reader focus:** is it about "you" and their problem, or about "we"?
- **specificity:** numbers, prices, times
- **benefit:** words about what the reader gains or avoids
- **clarity:** short, plain words
- **length:** 5 to 12 words is best
- **hype:** words like "revolutionary", "ultimate" or "elevate" lose points

The overall score is a **geometric mean**, so one fatal flaw drags it down rather than being averaged away. Each headline gets the single fix that would raise it most.

## Result

On the sample list, the three concrete, reader-first lines ("Your morning coffee for under $1 a cup") score 86 to 90. The brand-first hype line scores 27. It's a first-pass filter, not a substitute for a real test.

## How to run it

```bash
python headline_score.py sample_data/headlines.txt --brand Northwind
python -m unittest discover tests
```

One headline per line. Word lists are at the top of the script; add your category's benefit and hype words.
