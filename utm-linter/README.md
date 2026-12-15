# UTM Builder and Linter

Build clean tracking links, and catch the messy ones before they split your analytics.

## The problem

One person tags a link `Facebook / Paid Social`, another `fb / social`, a third forgets the medium. GA4 treats each spelling as a different source, so reports split into fragments and channel numbers stop adding up. Nobody notices until someone asks why "fb" and "facebook" are separate lines.

## Who it's for

Anyone who creates campaign links: media buyers, email marketers, social managers, agencies handing links to clients.

## What it does

- **build:** makes one tagged link, lower-cased and hyphenated, keeping any existing non-UTM parameters.
- **lint:** checks a list of links against `rules.json`. It flags missing source, medium or campaign, upper case, spaces or underscores, sources and mediums not on the approved list, and wrong pairs (for example `klaviyo` + `paid-social`).

## Result

On the 7 sample links it finds problems in 5, each with the corrected value to use.

## How to run it

```bash
python utm_tool.py build https://example.com/coffee --source facebook --medium paid-social --campaign "Spring Launch"
python utm_tool.py lint sample_data/links.csv
python -m unittest discover tests
```

Edit `rules.json` to set your approved sources, mediums and pairs.
