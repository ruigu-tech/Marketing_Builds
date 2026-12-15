# Offer Economics Calculator

Will this offer make money? The first-order loss, the lifetime value, the most you can pay per customer, and the break-even condition.

## The problem

"Free first bag plus gifts" offers are built to lose money on order one and make it back later. The maths often lives in someone's head. Nobody writes down the repeat rate the offer depends on, so when real customers behave differently, there is no line that tells you to stop.

## Who it's for

Founders, growth leads and agencies designing or reviewing a first-order offer, a subscription discount or a bundle.

## What it does

- Contribution on the first order (after discount, gifts, product, shipping and fees) and on every repeat order.
- Expected lifetime contribution per customer over a horizon of orders, at your retention rate.
- **Maximum CAC** that still breaks even, and the **payback order**.
- **The break-even condition:** the retention rate below which the offer loses money. Give that number an owner, and check it weekly with `subscription-churn-monitor`.

## Result

The sample offer (free $36 first bag, $9 of gifts, $33 CAC) loses $26 on order one and never pays back at 62% retention. It needs 78% to break even. That's the kind of gap to find before launch, not after six weeks of spend.

## How to run it

```bash
python offer_calc.py --price 36 --cogs 11 --shipping 6 --fees 0.03 --first-discount 1.0 --gifts 9 --retention 0.62 --cac 33
python offer_calc.py --price 36 --cogs 11 --shipping 6 --retention 0.7 --cac 25        # no first-order discount
python -m unittest discover tests
```
