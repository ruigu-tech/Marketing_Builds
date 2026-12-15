# audit-kit

Two audits an agency runs on every new account, email flows and landing pages, each scored, with fixes in priority order, in seconds.

When an agency takes on a new brand, the first week goes on audits. Someone clicks through Klaviyo to see which flows exist and whether they're live, then opens the landing page to check pixels, headlines and calls to action. It takes hours, two people do it differently, and the result is usually a long list with no order. The client wants to know what to fix first.

## Why this exists

Both audits are mostly checklists, and checklists are what software is for:

- **Email flows.** A brand without a live abandoned-checkout or post-purchase flow is leaving its easiest revenue behind. Whether those flows exist, are live and have enough messages can be checked mechanically.
- **Landing pages.** A missing Meta Pixel, a call to action buried 60 words down, two H1s, no social proof. These are visible in the HTML.

Automating the mechanical part leaves the auditor's time for the parts that need judgement: is the offer right, is the copy any good.

## What is in here

```
klaviyo_audit.py         Flow audit against a weighted core-flow checklist
lp_audit.py              Landing page audit: 13 checks on a URL or HTML file
checklists/
  klaviyo_flows.json     The 8 core flows, weights, minimum messages, why each matters
sample_data/
  klaviyo_flows.json     A fictional brand's flow export (5 flows, 3 problems)
  landing_page.html      A fictional landing page with planted issues
tests/
  test_audits.py         Statuses, priority order, perfect account, good and bad pages
docs/
  METHOD.md              Scoring, weights, every check and why it matters
```

## How it works

**`klaviyo_audit.py`** matches each core flow (welcome, abandoned checkout, abandoned cart, browse abandonment, post-purchase, win-back, sunset, replenishment) to the export by name or trigger, then scores it:

| Status | Points |
| --- | --- |
| Live with enough messages | Full weight |
| Live but too few messages ("thin") | 60% |
| Exists but draft or manual | 25% |
| Missing | 0 |

The score is out of 100, and fixes are sorted by points lost.

**`lp_audit.py`** parses the page and runs 13 weighted checks:

- call to action in the first 60 words (menu links don't count)
- one main call to action
- exactly one H1
- social proof present
- Meta Pixel installed
- analytics installed
- mobile viewport tag
- title of 30 to 60 characters
- meta description of 70 to 160 characters
- image alt text
- Open Graph tags
- no empty links
- five or fewer third-party scripts

## The trap

Treating the score as the audit. A page can score 100 here and still not convert, because the offer is weak or the copy is generic. The kit clears the mechanical issues so the human review can focus on those. It doesn't replace that review.

## Install

Python 3.9+, no packages.

```bash
cd audit-kit
```

## Use

```bash
python3 klaviyo_audit.py sample_data/klaviyo_flows.json
python3 klaviyo_audit.py sample_data/klaviyo_flows.json --out klaviyo-audit.md
python3 klaviyo_audit.py sample_data/klaviyo_flows.json --checklist my_checklist.json --json

python3 lp_audit.py sample_data/landing_page.html
python3 lp_audit.py https://example.com --out lp-audit.md
python3 lp_audit.py https://example.com --json

python3 -m unittest discover tests
```

On the sample brand the email audit scores 43/100, with "turn on the post-purchase flow and add a message" first. The landing page scores 22/100 with 10 fixes, starting with moving the call to action into the first screen and installing the Meta Pixel.

**Getting the Klaviyo export:** the shape is `{"account": ..., "flows": [{"name", "status", "trigger", "messages": [...], "last_30d": {"revenue"}}]}`. Build it from Klaviyo's Flows API, or ask an AI agent with the Klaviyo connector to write it out.

## Honest limits

- **Flow matching is by name and trigger.** A flow called "Series A" won't be recognised as a welcome series. Rename it, or add the word to `match` in the checklist.
- **It doesn't judge flow content.** Timing, copy and design need a human.
- **The landing page check reads the delivered HTML.** Pixels loaded later by Tag Manager may show as missing. Confirm with the Meta Pixel Helper before reporting it.
- **Weights are judgement calls** based on typical revenue impact, not measured benchmarks. Edit them for your niche.

## Attribution

Original work. The Open Graph check follows the public Open Graph protocol. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
