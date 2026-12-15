# Audit Kit

Two quick audits that agencies run on every new account: email flows and landing pages. Each one takes seconds and writes a scored report with the fixes in priority order.

## The problem

When an agency takes on a new brand, the first week goes on audits. Someone clicks through Klaviyo to see which flows exist and whether they are live, then opens the landing page to check pixels, headlines and calls to action. Each audit takes hours, two people do it differently, and the report rarely says what to fix first.

## Who it's for

Agency account managers, email marketers and CRO specialists auditing a DTC brand, for a pitch or the first week of an account.

## What's inside

### `klaviyo_audit.py`: email flow audit

Checks a flow export against eight core flows: welcome, abandoned checkout, abandoned cart, browse abandonment, post-purchase, win-back, sunset and replenishment. Each flow is scored by whether it exists, whether it is live, and whether it has enough messages, weighted by typical revenue impact. Fixes are ordered by points lost.

### `lp_audit.py`: landing page audit

Reads a URL or HTML file and checks 13 things that cost conversions or break tracking:

- calls to action: how far down the first one sits, and whether one main action stands out (menu links don't count)
- a single H1
- social proof
- Meta Pixel and analytics tags
- mobile viewport
- title and meta description length
- image alt text
- share previews
- empty links
- third-party script count

## Result

On the sample brand, the email audit scores 43/100 and puts "turn on the post-purchase flow" first. The landing page audit scores 22/100 and finds 10 fixes, starting with moving the call to action into the first screen and installing the Meta Pixel. Each takes under a second; doing the same checks by hand typically takes 1 to 2 hours per account.

## How to run it

Requires Python 3.9+ and no other packages.

```bash
python klaviyo_audit.py sample_data/klaviyo_flows.json --out klaviyo-audit.md
python lp_audit.py sample_data/landing_page.html --out lp-audit.md
python lp_audit.py https://example.com            # any live page

python -m unittest discover tests
```

## Use your own account

- **Klaviyo:** export your flows to JSON in the shape of `sample_data/klaviyo_flows.json` (name, status, trigger, messages, last 30 days' revenue). You can get this from the Klaviyo API's flows endpoint, or ask an AI agent with the Klaviyo connector to write it out.
- **Checklist:** edit `checklists/klaviyo_flows.json` to change flows, weights or minimum message counts for your niche.
