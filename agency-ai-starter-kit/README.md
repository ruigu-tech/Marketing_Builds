# agency-ai-starter-kit

A guide and ready-to-adapt templates for rolling out AI across a small marketing agency, with a few guardrails that keep quality up as usage grows.

Most agencies start with AI the same way: everyone gets a licence and is told to experiment. That's the right first phase. Within a few months, three problems show up. AI-written drafts reach managers and clients unchecked, and the reviewer spends longer fixing them than writing them would have taken. The best prompts and project context sit in one person's chat history, where nobody else can find them. And experts get interrupted with questions a shared knowledge base could answer in seconds. This kit is the second phase: a short set of shared rules, a shared place for knowledge, and a way to tell whether AI is actually helping.

## Why this exists

Long AI policies don't work in small teams. Nobody reads a 12-page document, and rules written by one person feel imposed. What works is:

1. **A simple split of the work** that everyone remembers: the person sets the goal, AI does the middle, the person checks the end. This kit calls it the 10/80/10 rule.
2. **Rules tied to values the team already holds.** "Verify before you send" lands better as part of "world-class experience" than as rule 7 of a policy.
3. **One shared place for context**, so every person and every AI tool works from the same facts.
4. **A before-and-after measure**, so the rollout can be judged on results, not enthusiasm.

## What is in here

```
guide/
  01-principles.md             The 10/80/10 rule, four habits, what AI is and isn't for here
  02-values-to-rules.md        Turning company values into five memorable AI rules
  03-shared-brain.md           A shared knowledge base using PARA, kept fresh
  04-rollout-plan.md           Baseline, then a 30/60/90-day rollout with owners
templates/
  ai-use-policy.md             One-page policy with placeholders for your values and tools
  review-checklist.md          The two-minute check before AI-assisted work leaves your hands
  onboarding-checklist.md      Day-one AI setup for every new hire
  prompt-library.md            A format for sharing prompts that work, with two examples
docs/
  METHOD.md                    Why the kit is shaped this way; adapting it; signs it's working
```

## How it works

| Week | Use |
| --- | --- |
| Before | Read the guide (15 minutes). Record three baseline numbers (see the rollout plan) |
| 1 | Adapt `ai-use-policy.md` with your values and tools; share it for comments; publish |
| 1 to 4 | Set up shared project spaces; run one team session; add the onboarding checklist |
| 5 to 8 | Start the prompt library; set up review bots (see `marketing-second-brain`) |
| 9 to 12 | Compare with the baseline; cut unused tools; update the policy |

## The trap

Writing rules that create a bottleneck. "All AI-assisted work must be approved by the head of operations" stops adoption and turns one person into a queue. Put the check with the person doing the work (the review checklist) and keep central control for tools and data access only.

The other trap is banning personal accounts without offering a shared one first. People will keep using what works; give them a better place to do it.

## Install

Nothing to install. Everything is Markdown. Copy the files into Google Docs, Notion, a Claude Project or your onboarding tool.

## Use

1. Read `guide/01` to `guide/04`.
2. Copy `templates/ai-use-policy.md`, replace every `[placeholder]`, and circulate it for comments before publishing.
3. Add `templates/onboarding-checklist.md` to every new hire's first day.
4. Put `templates/review-checklist.md` wherever drafts are submitted for review.
5. Seed `templates/prompt-library.md` with three prompts from each team.

## Honest limits

- **Written for agencies of roughly 10 to 60 people.** Larger organisations need formal data-governance and security review, which this kit doesn't cover.
- **Not legal or data-protection advice.** Check client contracts before putting client data into any AI tool.
- **The results claim is modest:** an early version was presented to one fully remote agency, and leadership asked for it in onboarding. Measure your own baseline and judge by your numbers.

## Attribution

Original work. The shared-brain structure applies Tiago Forte's PARA method from *Building a Second Brain*. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
