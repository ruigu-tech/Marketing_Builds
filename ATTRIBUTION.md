# Attribution

All code, prompts, templates and text in this repository are original work under the MIT License. Several tools apply public methods, frameworks or statistical formulas. They are credited here so readers can go to the source, check the reasoning and decide whether it applies to them.

Nothing here is copied from the sources below. Where a tool applies an idea, the idea belongs to its author; the implementation is mine.

## Summary

| Tool | Draws on | Type | What was used |
| --- | --- | --- | --- |
| `marketing-second-brain`, `agency-ai-starter-kit` | Tiago Forte, *Building a Second Brain* (2022) | Book | The PARA structure (Projects, Areas, Resources, Archives) for organising shared knowledge |
| `engagement-case-study` | Google re:Work, Project Aristotle | Public research summary | The five team dynamics used for the team score |
| `engagement-case-study` | US Army After-Action Review | Public method | The four AAR questions: planned, happened, why, keep or change |
| `ab-test-calculator` | Two-proportion z-test and sample size formula | Standard statistics | Textbook formulas; no specific source code |
| `headline-scorer` | Geometric mean scoring | Standard method | Combining part scores so one weak part cannot be averaged away |
| `copy-compliance-linter` | Meta Advertising Standards; general advertising-claim guidance | Public policy | Categories of risky claims, especially personal-attribute wording. Rules are paraphrased, not copied |
| `utm-linter` | Google Analytics campaign URL parameters | Public documentation | The five standard `utm_` parameters |
| `audit-kit` (`lp_audit.py`) | Open Graph protocol | Public specification | The `og:title` and `og:image` tags it checks |
| `competitor-ad-tracker` | Meta Ad Library | Public tool | Designed to compare exports of public ad data |
| `market-sizing` | TAM, SAM, SOM | Standard method | The three-level market model; the persona filter chain is my own structure |
| `shopify-cohort-ltv` | Cohort analysis | Standard method | Grouping by first-order month |
| `kill-hold-scale`, `scaling-planner`, `ad-fatigue-scanner`, `budget-pacing` | Practitioner rules of thumb | Common practice | Thresholds such as "2x CPA", "20% every 3 days" and "frequency above 3". These are widely shared heuristics, not published research. Treat them as defaults to tune |
| `feedback-to-rubric` | Anthropic Claude API (optional) | Software | Called only with `--llm`; not bundled |

## Notes on use

- **Frameworks are applied, not endorsed by their authors.** Google, the US Army and Tiago Forte have no connection to this repository.
- **Policies change.** Platform rules (Meta, Google) are paraphrased as of the time of writing. Check the current policy before relying on `copy-compliance-linter` for a regulated category.
- **Sample data is fictional.** Northwind Coffee, its people and its figures are invented. Any resemblance to a real brand is accidental.
