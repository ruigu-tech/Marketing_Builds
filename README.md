# Marketing builds by James Ruigu

Small, working tools that take the manual work out of performance marketing and agency operations. Each one solves a problem I hit while running growth teams for DTC brands, rebuilt here with sample data so anyone can try it.

| Project | What it does | Try it |
| --- | --- | --- |
| [marketing-second-brain](marketing-second-brain) | A shared team memory kept current by a scheduled AI agent: decisions, conflicts, feedback and review bots | `python scripts/brain_health.py examples/northwind-launch` |
| [feedback-to-rubric](feedback-to-rubric) | Turns a reviewer's scattered feedback into a rubric, then checks new drafts against it | `python rubric_builder.py sample_data/feedback.csv` |
| [dtc-daily-dashboard](dtc-daily-dashboard) | One page for Shopify, Meta, Google Ads, GA4 and Klaviyo, with a "what to do next" list | `python build_dashboard.py` |
| [audit-kit](audit-kit) | Scored Klaviyo-flow and landing-page audits in seconds | `python lp_audit.py https://example.com` |
| [agency-ai-starter-kit](agency-ai-starter-kit) | Guide and templates for rolling out AI across an agency with guardrails | Read the guide |

Every Python project runs on Python 3.9+ with no extra packages. Run `python -m unittest discover tests` inside a project to test it.

All brand names and figures in the sample data are fictional.

## About me

Project manager and marketing strategist based in Nairobi. I run cross-functional growth teams and build the AI systems that keep them in sync. [LinkedIn](https://www.linkedin.com/)
