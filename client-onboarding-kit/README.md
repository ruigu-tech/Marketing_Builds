# client-onboarding-kit

Set up a new client in minutes: an access tracker and a dated first-week plan, both from one config file.

The first week of a new account goes on chasing logins. Nobody is sure which accounts are still missing, who on the client side can grant them, or what access level each person needs. Audits start late, the team sits waiting, and the client's first impression of the agency is a string of "can you add me?" emails from different people.

## Why this exists

Onboarding is the same every time, with different names. What changes per client is short: who's on the team, which platforms the client uses, and who on their side grants each one. Everything else (the order of the first week, what to request, from whom) can be generated.

Getting it right early matters more than it seems. A clean, single access request with a tracker attached, and a dated plan shared on day one, sets the tone for the account. And the plan puts "write the source of truth" and "agree the top 5 fixes" into week one, before the work starts drifting.

## What is in here

```
onboarding_kit.py        Config to access tracker CSV and first-week plan
sample_data/
  client.json            A fictional client: 5 team members, 6 platforms
tests/
  test_onboarding.py     Working-day maths, role filtering, plan dates
docs/
  METHOD.md              Config format, role filtering, the default first week
```

## How it works

**Access tracker** (`access_tracker.csv`): one row per platform per team member who needs it, with access level, who grants it, status (starts as "requested") and the date needed (the first working day after kickoff). A platform can list `roles`, so only those team members get a row; without `roles`, everyone does.

**First week** (`first_week.md`): a dated checklist over five working days, with owners taken from team roles:

| Day | Work |
| --- | --- |
| 1 | Kickoff call; access request email with tracker; channel, board and shared folder |
| 2 | Chase missing access; collect brand kit, past results, offers, customer data |
| 3 | Audits; write the source of truth |
| 4 | Review audits; agree the top 5 fixes |
| 5 | Share the 30-day plan and the weekly report format with the client |

It ends with an "ask each person for" list, grouped by who grants access, so one email per person covers everything.

## The trap

Sending the tracker and walking away. Access requests stall when nobody chases them. The plan gives day 2 to chasing for a reason: book 15 minutes with the client contact to grant access live on a call if the email hasn't worked.

## Install

Python 3.9+, no packages.

```bash
cd client-onboarding-kit
```

## Use

```bash
python3 onboarding_kit.py sample_data/client.json --out out/
python3 -m unittest discover tests
```

Outputs go to `out/access_tracker.csv` and `out/first_week.md`. Import the CSV into a shared sheet and send it with the access email.

For the sample client, 5 team members and 6 platforms become 17 logins requested from 2 people, plus a 9-step first week ending with the 30-day plan on day 5.

## Honest limits

- **Working days only, no holidays.** Check the plan against public holidays in both countries.
- **The first-week plan is one agency's default.** Edit `DEFAULT_PLAN` to match your own process.
- **It doesn't send anything.** It prepares the tracker and the plan; a person sends the request.

## Attribution

Original work. See [ATTRIBUTION.md](../ATTRIBUTION.md).

## License

MIT, see [LICENSE](../LICENSE).
