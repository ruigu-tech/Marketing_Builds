# A/B Test Calculator

Plan a test before you run it, and call it honestly when it's done.

## The problem

Most marketing A/B tests are called too early. Someone sees B ahead after three days, declares a winner, and ships a change that was noise. Or a test runs for months because nobody worked out how many visitors it needed. Both waste traffic and lead to wrong decisions.

## Who it's for

CRO specialists, growth marketers and anyone testing landing pages, offers, emails or checkout changes.

## What it does

- **size:** visitors needed per variant to detect the smallest lift worth caring about (at 80% power and 95% confidence by default), and how many full weeks that takes at your traffic.
- **analyse:** conversion rates, lift, a 95% range for the lift, p-value and a plain verdict. If you give it the planned sample size, it refuses to call a test that hasn't reached it, even when the early result looks significant.

## Result

On the sample, B is +14% with p = 0.016 after 20,800 visitors, and the calculator says keep running, because 25,000 were planned. At 25,900 visitors B still wins (+14%, p = 0.009) and the call is safe.

## How to run it

```bash
python ab_test.py size --baseline 0.028 --mde 0.15 --daily-visitors 4000
python ab_test.py analyse --a-visitors 21000 --a-conversions 590 --b-visitors 20800 --b-conversions 668 --planned 25000
python -m unittest discover tests
```
