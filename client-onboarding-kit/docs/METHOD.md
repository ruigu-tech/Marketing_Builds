# Method

```
client.json
  |
  +──> team (name, email, role)
  +──> platforms (name, level, granted_by, roles?)
  +──> kickoff date, client contact
  |
  v
access tracker:  for each platform, for each team member whose role is listed (or all)
                 ──> row: platform, person, email, level, granted_by, "requested", needed by day 2
  |
  v
first week:      DEFAULT_PLAN (day offset, task, role) ──> date = kickoff + N working days
                 role "lead" = first team member; "pm" = member with role pm; "team" = whole team
  |
  v
access_tracker.csv   +   first_week.md (plan + "ask each person for" list)
```

## Config format

```json
{
  "client": "Northwind Coffee",
  "kickoff": "2027-02-01",
  "client_contact": "Maya (Founder)",
  "team": [{"name": "Alex", "email": "alex@agency.example", "role": "lead"}],
  "platforms": [
    {"name": "Klaviyo", "level": "Manager", "granted_by": "Maya (Founder)", "roles": ["lead", "email"]}
  ]
}
```

- Put the account lead first in `team`; they own the lead tasks.
- Give one person the role `pm`, or the lead owns those tasks too.
- Leave `roles` out of a platform everyone needs (such as the brand folder).
- Set `granted_by` when someone other than the main contact controls access (a developer for GA4, for example).

## Why least access by role

Asking for admin access to everything for everyone slows approval and worries clients. Requesting only what each role needs, at a stated level, gets faster yeses and shows the client you take their accounts seriously.

## Why the plan front-loads the source of truth

The first audits uncover facts (real prices, approved claims, past results) that every later deliverable depends on. Writing them down on day 3 (`marketing-second-brain`'s source of truth) prevents weeks of drafts built on wrong assumptions.

## Running it properly

1. Fill `client.json` during the sales handover.
2. Generate the kit the day before kickoff.
3. Send the access email with the tracker during or right after the kickoff call.
4. Update the tracker's status column daily until every row says "granted".
5. Present the day-5 plan using the audit results from `audit-kit`.
