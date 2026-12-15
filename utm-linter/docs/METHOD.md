# Method

```
BUILD                                   LINT
url + values                            links.csv (url column)
  |                                       |
  v                                       v
slug each value                         parse query string
(lower case, hyphens)                     |
  |                                       v
keep non-UTM params                     name case -> required present -> value format
  |                                       -> source approved -> medium approved
  v                                       -> source-medium pair allowed
clean link                                |
                                          v
                                        problems per link, with the fix
```

## Why it is built this way

**Slug, don't reject, when building.** People type "Spring Launch". The builder turns it into `spring-launch` rather than making them retype it, so the easy path is the correct one.

**Judge values even when the name is wrong.** A link with `UTM_SOURCE=tiktok` reports the bad name once, and still checks `tiktok` against the rules, so one mistake does not hide another.

**Pairs, not just lists.** `klaviyo` is an approved source and `paid-social` is an approved medium, but together they are wrong. Most UTM chaos comes from valid words in invalid combinations.

## A starter naming standard

| Parameter | Rule | Examples |
| --- | --- | --- |
| `utm_source` | The platform or partner | `facebook`, `google`, `klaviyo`, `tiktok` |
| `utm_medium` | The type of traffic | `paid-social`, `cpc`, `email`, `sms`, `organic-social` |
| `utm_campaign` | Campaign or flight, with date if recurring | `spring-launch`, `gift-guide-dec` |
| `utm_content` | The ad or link variant | `vid-morning-ritual-v2` |
| `utm_term` | Keyword (search only) | `coffee-subscription` |

## What each part decides

| Part | Decides | Does not decide |
| --- | --- | --- |
| `slug()` | The clean form of any value | Whether the value is right |
| `build()` | One correct link | Campaign naming |
| `lint()` | Every format and rule problem | Whether the campaign name is accurate |
| `rules.json` | What is approved | Anything else |

## Rolling it out

1. Agree `rules.json` with everyone who creates links, in one 20-minute meeting.
2. Use `build` (or a sheet that calls the same rules) for every new link.
3. Run `lint` on every campaign's link list before launch.
4. Review `rules.json` monthly; add new channels the day they launch.
