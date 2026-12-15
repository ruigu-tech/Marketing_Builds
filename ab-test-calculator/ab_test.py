"""Plan an A/B test before you run it, and call it honestly after.

  size     visitors needed per variant to detect a given lift, and how many days that takes
  analyse  lift, p-value, 95% confidence interval and a plain verdict for a finished test,
           including whether it reached the planned sample size (stopping early inflates false wins)

Usage:
    python ab_test.py size --baseline 0.028 --mde 0.15 --daily-visitors 4000
    python ab_test.py analyse --a-visitors 21000 --a-conversions 590 --b-visitors 20800 --b-conversions 668 --planned 25000
"""
import argparse
import json
import math
import sys
from statistics import NormalDist

Z = NormalDist()


def sample_size(baseline, mde, alpha=0.05, power=0.8):
    """Per-variant sample size for a two-sided two-proportion test. mde is relative (0.15 = +15%)."""
    p1, p2 = baseline, baseline * (1 + mde)
    za, zb = Z.inv_cdf(1 - alpha / 2), Z.inv_cdf(power)
    pbar = (p1 + p2) / 2
    n = (za * math.sqrt(2 * pbar * (1 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p2 - p1) ** 2
    return math.ceil(n)


def analyse(na, ca, nb, cb, alpha=0.05, planned=None):
    pa, pb = ca / na, cb / nb
    pooled = (ca + cb) / (na + nb)
    se_pooled = math.sqrt(pooled * (1 - pooled) * (1 / na + 1 / nb))
    z = (pb - pa) / se_pooled if se_pooled else 0
    p_value = 2 * (1 - Z.cdf(abs(z)))
    se = math.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
    zc = Z.inv_cdf(1 - alpha / 2)
    ci = ((pb - pa - zc * se) / pa, (pb - pa + zc * se) / pa) if pa else (0, 0)
    reached = planned is None or min(na, nb) >= planned
    if not reached:
        verdict = f"Too early to call: {min(na, nb):,} of {planned:,} planned visitors per variant. Keep running."
    elif p_value < alpha:
        verdict = f"B {'wins' if pb > pa else 'loses'}: the difference is statistically significant (p = {p_value:.3f})."
    else:
        verdict = f"No clear winner (p = {p_value:.2f}). Keep A, or re-test with a bigger change."
    return {"a_rate": pa, "b_rate": pb, "lift": (pb - pa) / pa if pa else 0, "p_value": p_value,
            "ci_low": ci[0], "ci_high": ci[1], "reached_plan": reached, "verdict": verdict}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("size")
    s.add_argument("--baseline", type=float, required=True, help="Current conversion rate, e.g. 0.028")
    s.add_argument("--mde", type=float, required=True, help="Smallest relative lift worth detecting, e.g. 0.15")
    s.add_argument("--daily-visitors", type=float, help="Total daily visitors split across both variants")
    s.add_argument("--alpha", type=float, default=0.05)
    s.add_argument("--power", type=float, default=0.8)
    s.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    an = sub.add_parser("analyse")
    for k in ("a-visitors", "a-conversions", "b-visitors", "b-conversions"):
        an.add_argument(f"--{k}", type=int, required=True)
    an.add_argument("--planned", type=int, help="Planned visitors per variant from 'size'")
    an.add_argument("--alpha", type=float, default=0.05)
    an.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    a = p.parse_args(argv)
    if a.cmd == "size":
        n = sample_size(a.baseline, a.mde, a.alpha, a.power)
        if a.json:
            days = math.ceil(2 * n / a.daily_visitors) if a.daily_visitors else None
            print(json.dumps({"per_variant": n, "total": 2 * n, "days": days}, indent=2))
            return 0
        print(f"# A/B test plan\n\nTo detect a {a.mde:.0%} lift on a {a.baseline:.2%} conversion rate "
              f"({a.power:.0%} power, {1 - a.alpha:.0%} confidence), you need **{n:,} visitors per variant** ({2 * n:,} total).")
        if a.daily_visitors:
            days = math.ceil(2 * n / a.daily_visitors)
            weeks = math.ceil(days / 7)
            print(f"\nAt {a.daily_visitors:,.0f} visitors a day that is {days} days. Run it for {weeks} full week(s) "
                  f"({weeks * 7} days) so every weekday is counted, and do not stop early.")
        return 0
    r = analyse(a.a_visitors, a.a_conversions, a.b_visitors, a.b_conversions, a.alpha, a.planned)
    if a.json:
        print(json.dumps(r, indent=2))
        return 0
    print("\n".join([
        "# A/B test result", "",
        "| | Visitors | Conversions | Rate |", "| --- | --- | --- | --- |",
        f"| A | {a.a_visitors:,} | {a.a_conversions:,} | {r['a_rate']:.2%} |",
        f"| B | {a.b_visitors:,} | {a.b_conversions:,} | {r['b_rate']:.2%} |", "",
        f"Lift: **{r['lift']:+.1%}** (95% range {r['ci_low']:+.1%} to {r['ci_high']:+.1%}), p = {r['p_value']:.3f}.", "",
        f"**{r['verdict']}**"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
