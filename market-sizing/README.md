# Market Sizing (TAM, SAM, SOM by persona)

A market-size model where every number shows its working, built persona by persona.

## The problem

Most market sizing is one big top-down number pulled from a report. It can't be challenged, it ignores who the brand actually sells to, and it never meets the real customer count. Investors and clients see through it.

## Who it's for

Founders writing a pitch, strategists building a growth plan, and agencies scoping a new account.

## What it does

- **TAM:** the whole category, in people and annual spend.
- **SAM per persona:** TAM narrowed by a written chain of filters, each with its own share and source, so anyone can question a single step.
- **SOM:** 1%, 3% and 5% of each SAM, valued at low, mid and high lifetime-value tiers.
- **Calibration:** compares today's real customer count with the SAM, to show whether the SOM targets are grounded or a stretch.

## Result

The illustrative coffee example sizes three personas at about 2 million people each. At 1% share, the cafe switchers alone are worth $1.5m to $6.3m depending on LTV. Its 4,200 real customers are 0.07% of SAM, a clear signal the 1% case is a growth target, not a forecast.

## How to run it

```bash
python market_size.py sample_data/coffee_subscription.json
python -m unittest discover tests
```

Copy the sample JSON, then replace the filters and sources with your own research. The figures in the sample are illustrative, not real market data.
