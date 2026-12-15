# Copy Compliance Linter

Catch risky claims in ads, emails and landing pages before a platform or regulator does.

## The problem

One phrase can get an ad account restricted or a brand a warning letter: "boosts immunity", "clinically proven", "Are you struggling with...?". Writers, and AI tools, produce these lines without meaning to, and reviewers miss them when they're skimming 30 variations at 6pm. It's cheapest to catch them before an ad is submitted.

## Who it's for

Copywriters, creative leads and agencies in health, wellness, supplements, food, finance and other regulated or sensitive categories.

## What it does

Checks copy against `rules.json` and reports each hit with its line, risk level, why it's risky and what to write instead. Rules cover:

- health and treatment claims
- "clinically proven" without a study
- weight-loss results
- personal-attribute wording that Meta rejects
- income promises
- superlatives that need proof
- absolute claims
- certification words like "organic" that need a certificate
- fake urgency

Add your client's own banned phrases to the same file.

## Result

On the six sample lines it flags 8 issues: 4 high-risk (an immunity claim, "detox", "clinically proven", a personal-attribute question), 2 medium and 2 low. It passes the line that is already specific and provable ("Rated 4.8 by 2,000 customers").

## How to run it

```bash
python compliance_lint.py sample_data/ad_copy.txt
python -m unittest discover tests
```

It exits with code 1 when there is a high-risk hit, so it can block a step in an automated workflow. This is a first check, not legal advice.
