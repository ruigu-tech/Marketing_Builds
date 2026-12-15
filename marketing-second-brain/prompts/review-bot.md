# Review bot setup

Make one bot per asset type (ads, emails, landing pages, blog posts, social). Each bot is a Claude Project, custom GPT or agent with:

1. **Instructions:** the contents of `brain/04_bots/review-bot.md`, with `{{ASSET_TYPE}}` and `{{RUBRIC_FILE}}` filled in.
2. **Knowledge:** the brain folder, synced daily by the update job, so the bot always reads the current source of truth.

## How the team uses it

1. The writer pastes the draft into the bot before tagging a reviewer.
2. The writer fixes everything marked `fix` or `fail`.
3. Only drafts marked `READY FOR HUMAN REVIEW` go to the reviewer.
4. The reviewer's feedback is logged by the daily job, so the rubric improves.

## Measure it

Track, per week: drafts sent to review, drafts sent back, and the top three feedback tags. If sent-back drafts do not fall within three weeks, the rubric is missing a rule; check `brain_health.py`'s proposed additions.
