# Method

```
TAM people x annual spend  ──>  TAM value
  |
  v
for each persona:
   people = TAM people
   for each filter: people = people x share      (label + source kept with each step)
   SAM = people
   SOM[s] = SAM x s for s in 1%, 3%, 5%
   value[s][tier] = SOM[s] x LTV(tier)
  |
  v
total SAM = sum of persona SAMs (a ceiling, because personas overlap)
calibration = actual customers / total SAM
```

## Definitions

| Term | Meaning here |
| --- | --- |
| TAM | Everyone who buys in the category, and what they spend a year |
| SAM | The people in one persona your product can realistically serve today |
| SOM | The share of SAM you could win: 1%, 3% or 5% |
| LTV tier | Low, mid and high lifetime value per customer, to show the range of SOM value |

## How to write a filter

A good filter is one observable trait, a share, and a source:

| Weak | Strong |
| --- | --- |
| "Interested in quality coffee, 40%" | "Buys whole bean or specialty coffee, 22%, [survey, year]" |
| "Likes subscriptions, 50%" | "Has an active food or drink subscription, 18%, [source]" |

Order filters from broad to narrow. Put the most reliable figure first, so the uncertain ones only apply to an already-narrow group.

## Sourcing rules

1. Every share gets a source, or the word "assumption".
2. Prefer the brand's own survey or customer data over third-party reports.
3. When two sources disagree, use the lower figure and note both.
4. Review the three weakest filters with the client before using the model.

## Reading the calibration

| Current customers as share of SAM | What it says |
| --- | --- |
| Under 0.1% | Early. A 1% SOM is a multi-year goal |
| 0.1 to 1% | Growing. The 1% case is a realistic medium-term target |
| Over 1% | Established. Check whether SAM is too narrow |

## Running it properly

1. Build one persona at a time with the team that knows those customers.
2. Run the model, then challenge the three filters with the weakest sources.
3. Use the SOM grid for planning ranges, not a single number.
4. Re-run yearly, or when a new persona emerges from `voc-miner` or customer surveys.
