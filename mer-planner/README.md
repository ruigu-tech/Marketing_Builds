# mer-planner

Work backwards from a profit goal to the ad numbers the media team should hold.

Media teams get a budget. Finance gets a profit target. Nothing connects the two, so a campaign can hit its ROAS target while the month still loses money once product costs, fixed costs and returning-customer revenue are counted. The team needs targets that tie straight to profit, and that the media buyer can check every day.

## Why this exists

MER (marketing efficiency ratio: total revenue ÷ total ad spend) is the simplest efficiency number that can't be gamed by attribution windows. But a MER target is only meaningful if it comes from the business's own margin and costs. This tool does that arithmetic:

1. **Gross profit** = revenue × gross margin.
2. **Maximum ad spend** = gross profit − fixed costs − profit target.
3. **MER to hold** = revenue ÷ maximum ad spend.
4. **Break-even MER**: where profit is exactly zero.
5. **Maximum CAC** = maximum ad spend ÷ expected new customers.

## What is in here

```
mer_plan.py              The planning maths and report
tests/
  test_mer.py            Targets, break-even MER, impossible targets
docs/
  METHOD.md              Formulas, margin definition, worked example
```

## How it works

Give it the period's revenue goal, gross margin (after product, shipping and payment fees), fixed costs, profit target, average order value and the share of orders from new customers. It returns the four targets in a table. If the profit target can't be reached even with zero ad spend, it says so and by how much.

## The trap

Using a gross margin that excludes shipping and fees. A "70% margin" on product alone can be 55% once shipping, payment fees and returns are in, and that difference can turn a profitable MER target into a loss. Use contribution margin per order, not product margin.

The second trap: holding MER while growth stalls. A high MER on a shrinking budget may just mean you're only buying the cheapest customers. Look at MER together with new-customer volume.

## Install

Python 3.9+, no packages.

```bash
cd mer-planner
```

## Use

```bash
python3 mer_plan.py --revenue 150000 --margin 0.62 --fixed 38000 --profit-target 15000 --aov 54 --new-share 0.6
python3 mer_plan.py --revenue 150000 --margin 0.62 --fixed 38000 --profit-target 15000 --aov 54 --json
python3 -m unittest discover tests
```

| Flag | Meaning |
| --- | --- |
| `--revenue` | Revenue goal for the period |
| `--margin` | Gross margin after product, shipping and payment fees, 0 to 1 |
| `--fixed` | Fixed costs for the period (team, tools, rent) |
| `--profit-target` | Profit you want left over (default 0 for break-even) |
| `--aov` | Average order value |
| `--new-share` | Share of orders from new customers (default 0.6) |

For the sample month ($150k revenue, 62% margin, $38k fixed costs, $15k profit target) it allows up to $40k on ads. That means holding an MER of 3.75 or better, and new customers at $24 or less. Below an MER of 2.73 the month loses money.

## Honest limits

- **One period, one margin.** Promotions change margin. Run it per period with that period's margin.
- **New-customer share is an input, not a forecast.** If ads bring more returning customers than expected, the CAC target is too generous.
- **No LTV.** It plans for this period's profit. If you deliberately buy customers at a loss for later orders, combine it with `offer-economics`.

## Attribution

Original work; standard contribution-margin arithmetic. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
