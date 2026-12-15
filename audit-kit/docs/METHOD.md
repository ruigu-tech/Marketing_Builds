# Method

```
KLAVIYO                                      LANDING PAGE
flow export + checklist                      URL or HTML file
  |                                            |
  v                                            v
for each core flow: find by name/trigger     parse: title, meta, H1s, images, links,
  |                                            scripts, CTA text and position (skip menus)
  v                                            |
missing / draft / thin / ok  ──> points        v
  |                                          13 weighted pass/fix checks
  v                                            |
score = points / total weight x 100            v
fixes sorted by points lost                  score = passed weight / total x 100
                                             fixes sorted by weight
```

## Flow weights and why

| Flow | Weight | Min messages | Why it matters |
| --- | --- | --- | --- |
| Welcome series | 20 | 3 | New subscribers are at peak interest; the first week sets whether they buy |
| Abandoned checkout | 20 | 2 | Shoppers who entered details and stopped; usually the highest revenue per recipient |
| Post-purchase | 15 | 2 | Sets expectations, reduces refunds, earns the review and the second order |
| Abandoned cart | 10 | 2 | Shoppers who added to cart but never reached checkout |
| Browse abandonment | 10 | 1 | Known visitors who looked at products; cheap steady revenue |
| Win-back | 10 | 2 | Customers past their usual buying window |
| Sunset | 10 | 1 | Removes non-openers to protect deliverability |
| Replenishment | 5 | 1 | Consumables only: reminds buyers before they run out |

Weights reflect typical revenue impact for a DTC brand. They are judgement calls, so adjust them in `checklists/klaviyo_flows.json`.

## Landing page checks and why

| Check | Weight | Why |
| --- | --- | --- |
| CTA within the first 60 words | 15 | Ad visitors decide quickly; the action must be visible without scrolling |
| Meta Pixel | 12 | Without it, paid social can't optimise or report conversions |
| Social proof | 10 | Strangers from an ad need evidence before buying |
| Analytics | 10 | No measurement, no improvement |
| Viewport tag | 10 | Most ad traffic is mobile; without it pages render zoomed out |
| One main CTA | 8 | Competing actions split attention |
| One H1 | 8 | One clear headline; also helps search |
| Title length | 5 | Shown in tabs and search results |
| Meta description | 4 | Shown in search and some link previews |
| Alt text | 4 | Accessibility, and a fallback when images fail |
| Open Graph | 4 | Controls how links look on WhatsApp and social |
| No empty links | 4 | Every click from an ad should go somewhere |
| Few scripts | 4 | Each third-party script slows the page |

## Why fixes are sorted by points lost

A missing high-weight item matters more than a thin low-weight one. Sorting by points lost puts the biggest revenue leak first, which is the order a client should fix things in.

## Running it properly

1. Run both audits in the first two days of a new account.
2. Confirm every pixel finding manually (see Honest limits in the README).
3. Put the top 5 fixes from both audits into the 30-day plan.
4. Re-run after fixes to show the score change in the first monthly report.
