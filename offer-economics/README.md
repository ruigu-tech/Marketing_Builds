# offer-economics

Will this offer make money? The first-order loss, lifetime value, maximum CAC, payback order, and the break-even condition, in one run.

"Free first bag plus gifts" offers are designed to lose money on the first order and earn it back later. The maths behind that usually lives in one person's head or a forgotten tab. The repeat rate the offer depends on is never written down, so when real customers behave differently there's no line that says stop. Teams find out from the bank balance, weeks later.

## Why this exists

Every loss-leading offer rests on one assumption: enough customers will come back. This tool makes that assumption a number you can check:

1. **First-order contribution** after discount, gifts, product, shipping and fees. Is it a loss, and how big?
2. **Repeat-order contribution.** What each later order earns.
3. **Lifetime contribution** over a set number of orders, at your retention rate.
4. **Maximum CAC** that still breaks even, and the **payback order**.
5. **The break-even condition**: the retention rate below which the offer loses money. This is the number to write down, give an owner, and watch weekly with `subscription-churn-monitor`.

## What is in here

```
offer_calc.py            Contribution maths, LTV curve, payback, break-even retention
tests/
  test_offer.py          Contribution, payback, break-even lands exactly on zero profit
docs/
  METHOD.md              Formulas, the retention model, worked example
```

No sample file: the inputs are a handful of numbers from your pricing and ad accounts.

## How it works

| Output | Formula |
| --- | --- |
| Contribution per order | Price paid − product cost − shipping − gifts − (price paid × payment fees) |
| Customers still buying at order n | retention^(n−1) |
| Lifetime contribution | First order + Σ repeat contribution × retention^(n−1), over `--horizon` orders |
| Maximum CAC | Lifetime contribution |
| Payback order | First order where cumulative contribution ≥ CAC |
| Break-even retention | Retention at which lifetime contribution equals CAC (found by bisection) |

## The trap

Setting retention from hope. The whole result swings on `--retention`. Use the real figure from `shopify-cohort-ltv` or `subscription-churn-monitor` once you have it. Until then, run the calculator at a pessimistic, an expected and an optimistic rate, and launch only if the pessimistic case is survivable.

And notice that deep first-order offers change retention. They attract deal-hunters who leave sooner, so a generous offer and your old retention rate are not compatible inputs.

## Install

Python 3.9+, no packages.

```bash
cd offer-economics
```

## Use

```bash
# Free $36 first bag, $9 of gifts, 62% retention, $33 CAC
python3 offer_calc.py --price 36 --cogs 11 --shipping 6 --fees 0.03 --first-discount 1.0 --gifts 9 --retention 0.62 --cac 33

# No first-order discount, better retention
python3 offer_calc.py --price 36 --cogs 11 --shipping 6 --retention 0.7 --cac 25

python3 offer_calc.py --price 36 --cogs 11 --shipping 6 --retention 0.7 --cac 25 --json
python3 -m unittest discover tests
```

| Flag | Meaning |
| --- | --- |
| `--price` | Full price per order |
| `--cogs`, `--shipping` | Product and shipping cost per order |
| `--fees` | Payment fees as a share of price paid (default 0.03) |
| `--first-discount` | 0 to 1; 1.0 means the first order is free |
| `--gifts` | Cost of free gifts on the first order |
| `--retention` | Share of customers who place each next order |
| `--cac` | Cost to acquire one customer |
| `--horizon` | Orders to count (default 12) |

The sample offer loses $26 on the first order and never pays back at 62% retention. It needs about 78% to break even. That gap should be found before launch, not after six weeks of spend.

## Honest limits

- **Constant retention is a simplification.** Real churn is heaviest after orders 1 and 2, then flattens. A constant rate overstates early survival and understates the loyal tail. Use cohort data when you have it.
- **No discounting of future cash.** Order 12 is worth the same as order 2 here. Over a year that's fine; over three years it isn't.
- **Contribution, not profit.** Fixed costs (team, tools, rent) are not included; see `mer-planner` for those.

## Attribution

Original work; standard unit-economics arithmetic. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
