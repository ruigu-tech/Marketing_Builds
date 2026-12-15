# market-sizing

A market-size model where every number shows its working, built persona by persona.

Most market sizing is one big number taken from an industry report: "a $27bn market". It can't be challenged, it ignores who the brand actually sells to, and it never meets the real customer count. Investors and clients see through it, and it gives the team nothing to plan with.

## Why this exists

A useful market model does three things a top-down number cannot:

1. **Shows its filters.** Each step from "everyone" to "people who might buy this" is a written share with a source, so anyone can challenge one step without throwing out the model.
2. **Works per persona.** A home-brew enthusiast, a cafe regular trying to spend less and a gift buyer are different markets, with different filters and different paths to purchase.
3. **Checks itself against reality.** Today's customer count, as a share of SAM, tells you whether a 1% SOM is a forecast or a stretch.

## What is in here

```
market_size.py           TAM, filter chain per persona, SOM grid, calibration
sample_data/
  coffee_subscription.json   Illustrative model: 3 personas, 3 LTV tiers (figures invented)
tests/
  test_market.py         Filter chain maths, SOM values, calibration, sample run
docs/
  METHOD.md              Definitions, how to write a filter, sourcing rules
```

## How it works

| Level | How it is built |
| --- | --- |
| **TAM** | People in the category × annual spend per person |
| **SAM per persona** | TAM people × each filter's share, in order. Every filter has a label and a source |
| **SOM** | 1%, 3% and 5% of each SAM, in customers and in value at low, mid and high lifetime value |
| **Calibration** | Your current customers ÷ total SAM |

## The trap

Multiplying optimistic filters. Five filters each a little generous compound into a SAM several times too large. Write the source next to every share. If you can't find one, use a conservative guess and label it "assumption", so the weakest links are visible.

And don't add the personas' SOMs together as if they don't overlap. A gift buyer can also be a ritual brewer. Use the total SAM as a ceiling, not a sum of targets.

## Install

Python 3.9+, no packages.

```bash
cd market-sizing
```

## Use

```bash
python3 market_size.py sample_data/coffee_subscription.json
python3 market_size.py sample_data/coffee_subscription.json --json
python3 -m unittest discover tests
```

Copy the sample JSON and replace every filter and source with your own research. The structure:

```json
{
  "name": "...",
  "tam": {"people": 150000000, "annual_spend_per_person": 180, "source": "..."},
  "ltv_tiers": [{"name": "low", "ltv": 72}, {"name": "mid", "ltv": 160}, {"name": "high", "ltv": 310}],
  "personas": [{"name": "...", "filters": [{"label": "...", "share": 0.55, "source": "..."}]}],
  "actual_customers": 4200
}
```

The illustrative example sizes three personas at about 2 million people each. At 1% share, the cafe switchers alone are worth $1.5m to $6.3m depending on LTV. Its 4,200 real customers are 0.07% of SAM: the 1% case is a growth target, not a forecast.

## Honest limits

- **Garbage in, garbage out.** The model is only as good as its filter shares. The sample's figures are invented for illustration.
- **Personas overlap.** See the trap above.
- **Static.** It sizes the market today, not its growth. Run it again yearly.

## Attribution

Original work; TAM, SAM and SOM are standard market-sizing levels. The persona filter chain is my own structure. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
