# Marketing Builds

Twenty-five small tools that replace the manual, repeated work in performance marketing and agency operations. Each is a plain Python script or a set of templates, with sample data, tests and a written method.

Most marketing teams do not lack dashboards. They lack the ten-minute checks that should happen every day and don't: is this ad tiring, are we on pace, did that subscription offer stop paying back, who owns the thing we agreed on the call? Those checks get skipped because each one means exporting data, opening a spreadsheet and remembering a rule of thumb. This repo writes the rule down and runs it in under a second.

> **Built from real work.** Every tool here started as a problem I hit while running cross-functional growth teams for DTC brands. The versions in this repo are rebuilt from scratch on a fictional brand (Northwind Coffee), so anyone can run them and no client data is involved.

## Why small tools

Three things I learned running growth teams:

1. **Most losses are slow, not sudden.** An ad fatigues over two weeks. A budget drifts 18% over plan by mid-month. Same-day cancellations creep from 10% to 29%. Each is obvious in hindsight and invisible day to day, because nobody compares this week with last week, line by line.
2. **Rules beat judgement when they're written down.** Teams make the same call (cut this ad? scale that one? is this test done?) dozens of times a week, each person with a different threshold. A shared, written rule gives a consistent answer and frees judgement for the cases that need it.
3. **The last mile is where engagements fail.** Plans are usually fine. What breaks is follow-through: a blocked item nobody escalates, a decision nobody wrote down, an offer whose break-even condition was never stated. Several tools here exist only to make the last mile visible.

So each tool does one job, explains its rule in plain words, and shows its working.

## What is in here

```
Paid media
  ad-fatigue-scanner/          Four fatigue signals per ad, this week against last
  kill-hold-scale/             Cut, hold or scale per ad, scaled to target CPA
  scaling-planner/             Day-by-day budget plan with stop rules
  budget-pacing/               Month-to-date spend against plan, and the daily fix
  creative-by-angle/           Ad names parsed into format, angle, creator; ranked
  utm-linter/                  Build clean UTM links; lint a list against rules

Ecommerce, finance and testing
  dtc-daily-dashboard/         Shopify, Meta, Google Ads, GA4, Klaviyo on one page
  shopify-cohort-ltv/          Retention and LTV by first-order month
  subscription-churn-monitor/  Same-day cancellations and a break-even alarm
  offer-economics/             First-order loss, LTV, max CAC, break-even retention
  mer-planner/                 Profit goal to MER and CAC targets
  market-sizing/               TAM, SAM per persona with sourced filters, SOM
  ab-test-calculator/          Sample size before; honest verdict after
  audit-kit/                   Scored Klaviyo flow and landing page audits

Creative and copy
  feedback-to-rubric/          Reviewer feedback to rubric; drafts checked against it
  headline-scorer/             Six-part headline score with the one fix to make
  voc-miner/                   Themes, objections and quotes from customer text
  copy-compliance-linter/      Risky health, money and policy wording
  competitor-ad-tracker/       New, stopped and longest-running competitor ads

Team operations and AI
  marketing-second-brain/      Shared team memory kept current by a scheduled agent
  meeting-to-actions/          Transcript to owners, dates, decisions
  weekly-outcomes-report/      Shipped, slipped, escalations, follow-through
  client-onboarding-kit/       Access tracker and dated first week
  engagement-case-study/       Benchmark card and after-action review
  agency-ai-starter-kit/       Guide and templates for rolling out AI with guardrails

docs/
  OPERATING-LOOP.md            How the tools chain into a daily, weekly and monthly rhythm
scripts/
  test_all.sh                  Runs every tool's tests
ATTRIBUTION.md                 Methods and sources each tool draws on
```

Every tool folder follows the same layout: a `README.md` (the problem, what's inside, how to run it, honest limits), a `docs/METHOD.md` (how the method works and how to tune it), the script, `sample_data/`, and `tests/`.

## Install

Requires Python 3.9 or newer. No packages to install.

```bash
git clone https://github.com/ruigu-tech/Marketing_Builds.git
cd Marketing_Builds
./scripts/test_all.sh          # optional: run all tests
```

Only one tool has an optional extra: `feedback-to-rubric` can call Claude for judgement rules if you `pip install anthropic`.

## Use

Each tool runs from its own folder on its own sample data, so you can see the output before you connect your own:

```bash
cd ad-fatigue-scanner
python3 fatigue_scan.py --make-sample
python3 fatigue_scan.py sample_data/ads_daily.csv
python3 fatigue_scan.py sample_data/ads_daily.csv --json     # machine-readable
```

Every reporting tool accepts `--json`, so you can feed its output into a sheet, a Slack bot, a scheduled job or an AI agent. Text tools (`headline-scorer`, `copy-compliance-linter`, `meeting-to-actions`) also read from standard input with `-`.

To run them on a schedule, see [docs/OPERATING-LOOP.md](docs/OPERATING-LOOP.md).

## The trap

Do not let the tools replace the conversation they are meant to start. A fatigue flag is a prompt to look at the ad, not an order to pause it. A "cut" from `kill-hold-scale` on a new audience test may be the wrong call if the test's purpose was learning, not return. Each tool states its rule in plain words so you can disagree with it on purpose. If the team stops reading the reasons and only follows the verdicts, the tools have made the team worse.

## Honest limits

- **The thresholds are starting points, not truths.** "Cut at 2x target CPA with no sale" or "scale 20% every 3 days" are common rules of thumb among practitioners, not platform rules or study results. Tune them to your account and say why.
- **Sample data is invented.** Every result quoted in the READMEs comes from the fictional sample, to show what the output looks like. Results on your account will differ.
- **Rules miss nuance.** The headline scorer, VoC miner and meeting parser use word lists and patterns. They are fast and predictable, and they catch roughly the obvious half. Use them as a first pass and read the output.
- **No live connectors.** Every tool reads CSV or JSON exports. That keeps them simple and safe, but someone (or something, like a scheduled AI agent) has to produce the export.

## Attribution

The methods draw on public frameworks and standard statistics, credited per tool in [ATTRIBUTION.md](ATTRIBUTION.md). All code and text in this repository is original.

## License

MIT. See [LICENSE](LICENSE).

## About

James Ruigu, project manager and marketing strategist in Nairobi. I run cross-functional growth teams and build the systems that keep them in sync. [LinkedIn](https://www.linkedin.com/in/james-ruigu/)
