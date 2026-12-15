# ab-test-calculator

Plan an A/B test before you run it, and call it honestly when it ends.

Most marketing A/B tests are called too early. Someone sees variant B ahead after three days, declares a winner, and ships a change that was noise. Or a test runs for months because nobody worked out how many visitors it needed. Both waste traffic, and the first one quietly fills the team's playbook with "learnings" that aren't true.

## Why this exists

A test needs two decisions made in advance, and one discipline at the end:

1. **The smallest lift worth detecting.** Detecting a 5% lift takes roughly nine times the traffic of a 15% lift. If your traffic can't support it, test a bigger change.
2. **The sample size that follows from it.** That fixes the run time before anyone sees a result.
3. **No calling it before the planned sample.** Checking a running test every day and stopping on the first significant result produces far more false winners than the 5% a 95% confidence level promises.

This tool does the first two in one command, and enforces the third: it won't call a test that hasn't reached its planned sample, even when the early numbers look significant.

## What is in here

```
ab_test.py               size (before) and analyse (after) commands
tests/
  test_ab.py             Sample size against a known value, significant, null and early results
docs/
  METHOD.md              The formulas, what power and MDE mean, why peeking breaks tests
```

## How it works

**size** uses the standard two-proportion sample size formula. Give it the baseline conversion rate, the minimum detectable effect (relative), confidence (default 95%) and power (default 80%). It returns visitors per variant and, with daily traffic, the days needed, rounded up to whole weeks so every weekday is counted.

**analyse** runs a two-sided two-proportion z-test and reports both rates, the relative lift, a 95% range for the lift, the p-value and a plain verdict:

| Verdict | When |
| --- | --- |
| Too early to call | The smaller variant is below the planned sample size |
| B wins / B loses | p below 0.05 after the planned sample |
| No clear winner | p of 0.05 or above after the planned sample |

## The trap

Testing tiny changes on small traffic. A button colour on a page with 2,000 visitors a week would need months to detect a realistic lift. Test bold changes (offer, headline, page structure) until traffic is large enough for details.

And "no clear winner" is a result, not a failure. It means the change didn't matter enough to detect, which is worth knowing before rolling it out everywhere.

## Install

Python 3.9+, no packages (uses `statistics.NormalDist` from the standard library).

```bash
cd ab-test-calculator
```

## Use

```bash
# Before: how many visitors to detect +15% on a 2.8% conversion rate?
python3 ab_test.py size --baseline 0.028 --mde 0.15 --daily-visitors 4000

# After: is B better?
python3 ab_test.py analyse --a-visitors 21000 --a-conversions 590 --b-visitors 20800 --b-conversions 668 --planned 25000

python3 ab_test.py size --baseline 0.028 --mde 0.15 --json
python3 ab_test.py analyse --a-visitors 26000 --a-conversions 730 --b-visitors 25900 --b-conversions 829 --planned 25000 --json
python3 -m unittest discover tests
```

The size example needs 25,979 visitors per variant: 13 days at 4,000 a day, run for 2 full weeks. In the first analyse example B is up 14% with p = 0.016, but the verdict is "too early" at 20,800 of 25,000 planned. At 25,900 visitors B wins at p = 0.009.

## Honest limits

- **Conversion rates only.** It handles yes/no outcomes (bought or not), not revenue per visitor or AOV, which need different tests.
- **Two variants.** For A/B/C tests, compare each variant with A and divide 0.05 by the number of comparisons.
- **Fixed-horizon testing.** If you need to stop early safely, use a sequential testing method; this tool deliberately doesn't support peeking.
- **Platform split tests** (Meta A/B tests, Google experiments) have their own statistics. Use this for your own website and email tests.

## Attribution

Standard statistics: the two-proportion z-test and its sample size formula, implemented from the textbook definitions. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
