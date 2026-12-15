"""Set up a new client in minutes: an access tracker and a dated first-week plan.

The first week of a new account is lost chasing logins. Nobody knows which
accounts are still missing, who on the client side can grant them, or what
access level each person needs. This reads one config file and writes:

  - access_tracker.csv   every platform x team member, with level needed, who grants it, status
  - first_week.md        a day-by-day checklist starting on the kickoff date, with owners

Usage:
    python onboarding_kit.py sample_data/client.json --out out/
"""
import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

DEFAULT_PLAN = [
    (0, "Kickoff call: goals, KPIs, decision owners, approval process", "lead"),
    (0, "Send the access request email with the tracker attached", "lead"),
    (0, "Create the client channel, project board and shared folder", "pm"),
    (1, "Chase missing access; confirm each login works", "pm"),
    (1, "Collect brand kit, past results, offers and customer data", "pm"),
    (2, "Audits: ad accounts, analytics and tracking, email flows, site", "team"),
    (2, "Write the source of truth: offer, prices, approved claims, audience", "lead"),
    (3, "Review audits as a team; agree the top 5 fixes", "lead"),
    (4, "Share the 30-day plan and the first weekly report format with the client", "lead"),
]


def workday(start, n):
    d, added = start, 0
    while added < n:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            added += 1
    return d


def build(cfg):
    start = dt.date.fromisoformat(cfg["kickoff"])
    roles = {"lead": cfg["team"][0]["name"], "pm": next((m["name"] for m in cfg["team"] if m.get("role") == "pm"), cfg["team"][0]["name"]),
             "team": "Whole team"}
    access = []
    for plat in cfg["platforms"]:
        for m in cfg["team"]:
            if plat.get("roles") and m.get("role") not in plat["roles"]:
                continue
            access.append({"platform": plat["name"], "person": m["name"], "email": m["email"],
                           "level": plat.get("level", "admin"), "granted_by": plat.get("granted_by", cfg["client_contact"]),
                           "status": "requested", "needed_by": workday(start, 1).isoformat()})
    plan = [{"date": workday(start, day) if day else start, "task": task, "owner": roles[role]} for day, task, role in DEFAULT_PLAN]
    return access, plan


def first_week_md(cfg, access, plan):
    lines = [f"# {cfg['client']}: first week", "", f"Kickoff {cfg['kickoff']}. Client contact: {cfg['client_contact']}.", "",
             "| Date | Task | Owner | Done |", "| --- | --- | --- | --- |"]
    lines += [f"| {p['date']:%a %d %b} | {p['task']} | {p['owner']} | [ ] |" for p in plan]
    by_grant = {}
    for a in access:
        by_grant.setdefault(a["granted_by"], set()).add(a["platform"])
    lines += ["", "## Access to request", "", f"{len(access)} logins across {len({a['platform'] for a in access})} platforms. Ask each person for:", ""]
    lines += [f"- **{who}:** {', '.join(sorted(p))}" for who, p in by_grant.items()]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("config", type=Path)
    p.add_argument("--out", type=Path, default=Path("out"))
    a = p.parse_args(argv)
    cfg = json.loads(a.config.read_text(encoding="utf-8"))
    access, plan = build(cfg)
    a.out.mkdir(parents=True, exist_ok=True)
    with (a.out / "access_tracker.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(access[0]))
        w.writeheader()
        w.writerows(access)
    (a.out / "first_week.md").write_text(first_week_md(cfg, access, plan), encoding="utf-8")
    print(f"Wrote {a.out / 'access_tracker.csv'} ({len(access)} logins) and {a.out / 'first_week.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
