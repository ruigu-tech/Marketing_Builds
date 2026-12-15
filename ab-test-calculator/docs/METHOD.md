# Method

```
BEFORE                                         AFTER
baseline p1, MDE (relative)                    visitors and conversions for A and B
  |                                              |
  v                                              v
p2 = p1 x (1 + MDE)                            pA, pB, pooled p
  |                                              |
  v                                              v
n per variant = (z_a x sqrt(2 p(1-p))          z = (pB - pA) / SE_pooled
     + z_b x sqrt(p1(1-p1) + p2(1-p2)))^2        p-value = 2 x (1 - Phi(|z|))
     / (p2 - p1)^2                               95% range for lift from unpooled SE
  |                                              |
  v                                              v
days = 2n / daily visitors, rounded            reached planned n?  no ──> "too early"
  up to whole weeks                              | yes
                                                 v
                                               p < alpha ──> wins / loses, else no winner
```

Here p is the average of p1 and p2, z_a = 1.96 for 95% confidence (two-sided), and z_b = 0.84 for 80% power.

## Terms

| Term | Plain meaning |
| --- | --- |
| Baseline | Today's conversion rate on the page or email |
| MDE | Minimum detectable effect: the smallest relative lift you'd act on |
| Confidence (1 − alpha) | How often a "no real difference" test correctly shows no winner |
| Power | How often a real lift of at least the MDE is detected |
| p-value | How surprising the result would be if there were no real difference |

## Why peeking breaks tests

At 95% confidence, a test with no real difference shows a false winner 5% of the time, if you look once at the end. Check it every day and stop at the first p below 0.05, and the false-winner rate climbs well above 5%, because you have given chance many tries. Fixing the sample size in advance, and refusing early verdicts, keeps the 5% honest.

## Rules of thumb for MDE

| Weekly visitors per variant | Realistic MDE |
| --- | --- |
| Under 5,000 | 25%+: test bold changes only |
| 5,000 to 25,000 | 10 to 20% |
| Over 25,000 | 5 to 10% |

## Running it properly

1. Write the hypothesis and the MDE before building anything.
2. Run `size`; if the run time is over 6 weeks, test a bigger change.
3. Launch, split traffic evenly, and don't look at results until the planned date.
4. Run `analyse` with `--planned`, and record the result whether it won, lost or tied.
