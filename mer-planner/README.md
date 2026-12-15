# MER Target Planner

Work backwards from a profit goal to the ad numbers the media team should hold.

## The problem

Media teams get a budget, and finance gets a profit target, but nothing connects the two. A campaign can hit its ROAS target and the month can still lose money once product costs, fixed costs and returning-customer revenue are counted. The team needs targets that tie straight to profit.

## Who it's for

Founders, finance leads and agency strategists setting monthly paid media targets.

## What it does

From revenue, gross margin, fixed costs and a profit target it gives:

- **maximum ad spend**
- **MER to hold** (total revenue per $1 of total ad spend)
- MER where profit hits zero
- **maximum cost per new customer**, using your AOV and new-customer share

## Result

For the sample month ($150k revenue, 62% margin, $38k fixed, $15k profit target): up to $40k on ads, MER of 3.75 or better, and new customers at $24 or less. Below an MER of 2.73 the month loses money.

## How to run it

```bash
python mer_plan.py --revenue 150000 --margin 0.62 --fixed 38000 --profit-target 15000 --aov 54 --new-share 0.6
python -m unittest discover tests
```
