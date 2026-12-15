# Client Onboarding Kit

Set up a new client in minutes: an access tracker and a dated first-week plan, from one config file.

## The problem

The first week of a new account goes on chasing logins. Nobody is sure which accounts are still missing, who on the client side can grant them, or what level each person needs. Audits start late, the team waits, and the client's first impression is a string of "can you add me?" emails.

## Who it's for

Agency account managers and project managers starting a new client, and freelancers onboarding onto a brand.

## What it does

Reads one JSON file (the client, kickoff date, client contact, your team with roles, the platforms with the access level and who grants it) and writes:

- **`access_tracker.csv`:** every platform and team member who needs it, with level, who grants it, status and the date needed. It only includes people whose role needs that platform.
- **`first_week.md`:** a day-by-day checklist from kickoff (working days only), with owners. Kickoff, access, data collection, audits, source of truth, top fixes, 30-day plan. It also gives a short "ask each person for" list, grouped by who on the client side grants access.

## Result

For the sample client, 5 team members and 6 platforms come out as 17 logins requested from 2 people in one email, plus a 9-step first week ending with the 30-day plan on day 5.

## How to run it

```bash
python onboarding_kit.py sample_data/client.json --out out/
python -m unittest discover tests
```

Edit `DEFAULT_PLAN` in the script to match your agency's own first week.
