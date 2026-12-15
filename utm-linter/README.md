# utm-linter

Build clean tracking links, and catch the messy ones before they split your analytics.

One person tags a link `Facebook / Paid Social`, another `fb / social`, a third forgets the medium. Analytics treats each spelling as a different source, so the channel report breaks into fragments and the numbers stop adding up. Nobody notices until someone asks why "fb" and "facebook" are separate lines, and by then months of data are split.

## Why this exists

UTM parameters are free-text, case-sensitive and typed by hand by many people. The fix is boring and reliable:

1. **A short approved list** of sources and mediums, and which go together.
2. **One format:** lower case, hyphens, no spaces.
3. **A check before links go live**, not a clean-up afterwards.

This tool does the first two in `rules.json` and the third on any list of links.

## What is in here

```
utm_tool.py              build (one clean link) and lint (check a list)
rules.json               Approved sources, mediums and source-medium pairs
sample_data/
  links.csv              7 fictional links, 5 with problems
tests/
  test_utm.py            Slugging, building, clean and broken links
docs/
  METHOD.md              The checks, the naming standard, how to roll it out
```

## How it works

**build** takes a URL and the values, lower-cases and hyphenates them, keeps any non-UTM parameters already on the URL, and replaces any old UTM values.

**lint** checks each link for:

| Check | Example it catches |
| --- | --- |
| Required parameters present | No `utm_medium` |
| Parameter names lower case | `UTM_SOURCE=tiktok` |
| Values lower case with hyphens | `Paid Social`, `Spring_Launch` |
| Source on the approved list | `fb` |
| Medium on the approved list | `social` |
| Source and medium belong together | `klaviyo` + `paid-social` |

Each problem comes with the corrected value to use.

## The trap

A rules file nobody maintains. If a new channel launches and nobody adds it to `rules.json`, people start ignoring the linter's warnings. Give the file an owner, and add new sources the day they are needed.

## Install

Python 3.9+, no packages.

```bash
cd utm-linter
```

## Use

```bash
python3 utm_tool.py build https://example.com/coffee --source facebook --medium paid-social --campaign "Spring Launch" --content "VID morning ritual"
python3 utm_tool.py lint sample_data/links.csv
python3 utm_tool.py lint sample_data/links.csv --json
python3 utm_tool.py lint my_links.csv --rules my_rules.json
python3 -m unittest discover tests
```

`lint` reads a CSV with a `url` column and exits with code 1 if any link has a problem, so it can block a step in an automated workflow.

On the 7 sample links it finds problems in 5, each with the corrected value.

## Honest limits

- **It checks format, not truth.** A perfectly formatted link with the wrong campaign name passes.
- **It cannot fix history.** Links already in analytics stay split. Use channel groupings in GA4 to merge old values.
- **Platform auto-tagging** (Google's `gclid`, Meta's `fbclid`) is separate and not checked.

## Attribution

Original work. Parameter names follow Google Analytics campaign URL conventions. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
