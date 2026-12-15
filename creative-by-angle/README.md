# creative-by-angle

Find out which formats, angles and creators actually sell, using the ad names your team already writes.

Ads Manager reports per ad. Creative decisions are made per idea: do customer quotes beat discounts? Is this creator worth rebooking? Does video earn its production cost over statics? Answering that means exporting, splitting names by hand and building pivot tables. So most teams never do it, and the next round of briefs is written on gut feel.

## Why this exists

If ads are named to a convention, such as `VID_morning-ritual_Nate_v1` for format, angle, creator and version, the name already holds the creative analysis. Split it, group by each part, and the account answers its own creative questions:

- which **angles** earn the most per dollar
- which **formats** work for this product
- which **creators** to book again

It also catches ads that break the naming convention. Those are invisible in this analysis, and in every other one the team tries to run.

## What is in here

```
creative_analysis.py     Name parser, per-attribute totals, ranked report
sample_data/
  ads.csv                12 fictional ads, one with a broken name
tests/
  test_creative.py       Parsing, totals, ranking, unparsed names
docs/
  METHOD.md              Naming conventions, the maths, minimum-spend rule
```

## How it works

1. Split every `ad_name` by the separator (`_` by default) into the parts named in `--pattern`.
2. For each part (format, angle, creator, ...) add up spend, impressions, clicks, purchases and revenue across all ads sharing that value.
3. Work out CTR, CPA and ROAS from the totals, never by averaging per-ad ratios.
4. Drop values below `--min-spend`, so one lucky $40 ad can't top the table.
5. Rank by ROAS and name the best and weakest per part.
6. List every name that didn't fit the pattern.

## The trap

Reading attribute results as causes. "Customer-quote ads have the best ROAS" may be because the team put customer quotes on the best audience. Check that the winners were not handed the easy placements, then confirm with a proper test (`ab-test-calculator`) before re-briefing everything around one angle.

And keep versions out of the analysis. `version` is in the default pattern only so names parse; the report skips it.

## Install

Python 3.9+, no packages.

```bash
cd creative-by-angle
```

## Use

```bash
python3 creative_analysis.py sample_data/ads.csv --min-spend 300
python3 creative_analysis.py sample_data/ads.csv --pattern format_angle_creator_version --sep _
python3 creative_analysis.py my_ads.csv --pattern brand-format-angle --sep -
python3 creative_analysis.py sample_data/ads.csv --json
python3 -m unittest discover tests
```

CSV columns: `ad_name, spend, impressions, clicks, purchases, revenue`. Export the ad level for 30 to 90 days.

On the sample, the "customer-quote" and "morning-ritual" angles return 2.3 to 2.4x while "gift-guide" and "unboxing" return under 0.6x. One creator is clearly behind the rest, and one ad name breaks the convention.

## Honest limits

- **Only as good as the naming.** Inconsistent spelling (`price-per-cup` against `pricepercup`) splits one angle into two. Fix names at the source.
- **Correlation, not causation.** See the trap above.
- **No significance testing.** Small differences between attributes with little spend mean nothing. Use `--min-spend` and treat close calls as ties.
- **Attribution is the platform's.** ROAS comes from the platform's reported revenue.

## Attribution

Original work. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
