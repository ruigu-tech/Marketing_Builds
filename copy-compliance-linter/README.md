# copy-compliance-linter

Catch risky claims in ads, emails and landing pages before a platform, a regulator or a client's legal team does.

One phrase can get an ad rejected, an ad account restricted, or a brand a warning: "boosts immunity", "clinically proven", "Are you struggling with...?". Writers produce these lines without meaning to, and AI drafting tools produce them often. Reviewers miss them when they're checking 30 variations at the end of the day. The cheapest place to catch them is before the copy leaves the writer.

## Why this exists

Most risky claims fall into a handful of patterns:

- **Health and treatment claims:** cures, treats, prevents, detox, boosts immunity
- **Proof claims** without proof: clinically proven, scientifically tested
- **Weight and body results:** lose 10 lbs, burn fat
- **Personal attributes:** "Are you overweight?" or "your debt". Meta's ad standards reject ads that imply they know something personal about the viewer
- **Money promises:** guaranteed income, get rich
- **Unsupported superlatives and absolutes:** best, #1, 100% natural, works for everyone
- **Certification words** without a certificate: organic, vegan
- **Fake urgency:** last chance, only 3 left

These are patterns, so a pattern-matcher catches them reliably. The tool explains each hit and suggests what to write instead, so the writer learns the rule instead of guessing.

## What is in here

```
compliance_lint.py       Line-by-line checker; table, JSON, strict and stdin modes
rules.json               Categories, patterns, risk level, why, what to write instead
sample_data/
  ad_copy.txt            Six fictional lines with planted problems
tests/
  test_lint.py           Health and attribute hits, clean copy passes
docs/
  METHOD.md              Rule format, risk levels, adding client rules
```

## How it works

Each line is checked against every rule in `rules.json`. Every match is reported with its line number, risk (high, medium or low), the matched words, why it's risky and what to write instead. Results are sorted high risk first.

Exit codes make it usable in automated workflows:

| Mode | Exits 1 when |
| --- | --- |
| default | Any high-risk hit |
| `--strict` | Any hit at all |

Put `compliance-ignore` anywhere on a line to skip it, for claims that are approved and documented.

## The trap

Treating a clean result as legal approval. The linter catches the common patterns; it doesn't know your product, your evidence or your market's law. A supplement, finance or health brand still needs a qualified reviewer. This tool just makes sure that reviewer isn't spending their time on "clinically proven" for the third time this week.

The second trap is overusing `compliance-ignore`. Every ignored line should have a documented approval behind it.

## Install

Python 3.9+, no packages.

```bash
cd copy-compliance-linter
```

## Use

```bash
python3 compliance_lint.py sample_data/ad_copy.txt
python3 compliance_lint.py ads/*.txt                         # many files
cat draft.txt | python3 compliance_lint.py -                 # from stdin
python3 compliance_lint.py --json sample_data/ad_copy.txt    # machine-readable
python3 compliance_lint.py --strict draft.txt                # fail on any hit
python3 compliance_lint.py draft.txt --rules client_rules.json
python3 -m unittest discover tests
```

On the six sample lines it flags 8 issues: 4 high-risk (an immunity claim, "detox", "clinically proven" and a personal-attribute question), 2 medium and 2 low. It passes the line that is already specific and provable ("Rated 4.8 by 2,000 customers").

## Honest limits

- **Patterns, not meaning.** "This won't cure your Monday blues" is flagged; a cleverly worded implied claim may not be.
- **Rules are paraphrased from public policies as of writing.** Platforms change their rules; check the current Meta and Google policies for regulated categories.
- **English only.**
- **Not legal advice.**

## Attribution

Original work. Rule categories paraphrase Meta's Advertising Standards and general advertising-claim guidance. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
