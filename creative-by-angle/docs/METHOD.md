# Method

```
ad export (one row per ad)
  |
  v
split ad_name by separator  ──does not fit pattern──>  "breaks convention" list
  |
  v
for each part (format, angle, creator):
   group ads by value, sum spend / impressions / clicks / purchases / revenue
  |
  v
ratios from totals: CTR, CPA, ROAS
  |
  v
drop values under --min-spend
  |
  v
rank by ROAS; best and weakest per part
```

## Why it is built this way

**Ratios from totals.** Averaging per-ad ROAS gives a $20 ad the same say as a $2,000 ad. Summing first weights every result by the money behind it.

**A minimum spend.** Without it, the top of every table is a tiny ad that got two lucky sales. The default of 0 shows everything; set `--min-spend` to about one or two target CPAs.

**Broken names reported, not guessed.** Guessing which part of a messy name is the angle would quietly corrupt the results. Listing them gets them fixed at the source.

## A naming convention that works

| Part | Values | Example |
| --- | --- | --- |
| format | `VID`, `IMG`, `CAR` (carousel), `UGC` | `VID` |
| angle | short, hyphenated, from a fixed list | `price-per-cup` |
| creator | first name, or `Studio` for in-house | `Nate` |
| version | `v1`, `v2` | `v2` |

Keep the angle list in your brief template so writers can't invent near-duplicates.

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `parse()` | Whether a name fits and what each part is | How to rename bad names |
| `analyse()` | Totals and ratios per value | Whether differences are significant |
| `report()` | Order and best/weakest call-outs | What to brief next |

## Running it properly

1. Agree the naming convention before launch and put it in the brief template.
2. Run monthly on 30 to 90 days of data, with `--min-spend` at one to two target CPAs.
3. Fix every name in the "breaks convention" list.
4. Take the best angle and creator into the next brief, and test the weakest against it once more before retiring it.
