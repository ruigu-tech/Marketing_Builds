"""Pull the tasks, owners, due dates and decisions out of a meeting transcript.

Works on any plain transcript with "Speaker: what they said" lines (Fathom,
Zoom, Google Meet and Otter exports all work once saved as text). Finds
commitments ("I'll...", "can you...", "action item"), works out who owns
each and when it's due, lists decisions, and writes a follow-up you can post
in Slack plus a CSV you can import into ClickUp, Asana or a sheet.

No AI needed: it uses plain rules, so it is fast, free and predictable. Check
the list before posting it, and add what the rules missed.

Usage:
    python meeting_actions.py sample_data/standup.txt --date 2027-01-11 [--csv tasks.csv]
"""
import argparse
import json
import csv
import datetime as dt
import re
import sys
from pathlib import Path

LINE_RE = re.compile(r"^(?:\[?\d{1,2}:\d{2}(?::\d{2})?\]?\s*)?([A-Z][\w .'-]{0,30}?):\s*(.+)$")
COMMIT_RE = re.compile(r"\b(i'll|i will|i can take|i'm going to|i am going to|let me|action item)\b", re.I)
ASK_RE = re.compile(r"^(?:(?P<name>[A-Z][a-z]+),?\s+)?(?:can you|could you|please|would you)\b", re.I)
ASK_INLINE_RE = re.compile(r"\b(?P<name>[A-Z][a-z]+),\s+(?:can you|could you|please)\b")
DECISION_RE = re.compile(r"\b(we('ve)? decided|let's go with|agreed|we'll go with|decision is|final answer)\b", re.I)
WEEKDAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]


def due_from(text, today):
    t = text.lower()
    if "today" in t or "eod" in t or "end of day" in t:
        return today
    if "tomorrow" in t:
        return today + dt.timedelta(days=1)
    if "next week" in t:
        return today + dt.timedelta(days=7 - today.weekday())
    if "end of week" in t or "eow" in t:
        return today + dt.timedelta(days=(4 - today.weekday()) % 7)
    for i, day in enumerate(WEEKDAYS):
        if re.search(rf"\b{day}\b", t):
            return today + dt.timedelta(days=(i - today.weekday()) % 7 or 7)
    m = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", t)
    return dt.date.fromisoformat(m.group(1)) if m else None


def clean_task(text):
    t = re.sub(r"^((okay|ok|so|yeah|yes|sure|great|and|also)[,.!]?\s+)+", "", text.strip(), flags=re.I)
    return t[0].upper() + t[1:] if t else t


def extract(transcript, today):
    tasks, decisions, speakers = [], [], []
    for raw in transcript.splitlines():
        m = LINE_RE.match(raw.strip())
        if not m:
            continue
        speaker, text = m.group(1).strip(), m.group(2).strip()
        if speaker not in speakers:
            speakers.append(speaker)
        for sentence in re.split(r"(?<=[.!?])\s+", text):
            owner = None
            ask = ASK_RE.search(sentence) or ASK_INLINE_RE.search(sentence)
            if ask:
                owner = ask.groupdict().get("name") or "Unassigned"
                if owner and owner.lower() in ("can", "could", "please", "would"):
                    owner = "Unassigned"
            elif COMMIT_RE.search(sentence):
                owner = speaker
            if owner:
                tasks.append({"owner": owner, "task": clean_task(sentence), "due": due_from(sentence, today), "said_by": speaker})
            if DECISION_RE.search(sentence) and len(sentence.split()) >= 4:
                decisions.append({"decision": clean_task(sentence), "said_by": speaker})
    return {"tasks": tasks, "decisions": decisions, "speakers": speakers}


def report(r, title):
    lines = [f"*{title}: follow-ups*", ""]
    if r["decisions"]:
        lines += ["*Decisions*"] + [f"• {d['decision']} ({d['said_by']})" for d in r["decisions"]] + [""]
    lines.append("*Actions*")
    for t in sorted(r["tasks"], key=lambda t: (t["owner"], t["due"] or dt.date.max)):
        due = f" by {t['due']:%a %d %b}" if t["due"] else ""
        lines.append(f"• *{t['owner']}*{due}: {t['task']}")
    unassigned = sum(t["owner"] == "Unassigned" for t in r["tasks"])
    undated = sum(t["due"] is None for t in r["tasks"])
    lines += ["", f"_{len(r['tasks'])} actions, {unassigned} without an owner, {undated} without a date. Please fill the gaps in the thread._"]
    return "\n".join(lines) + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    p.add_argument("transcript", help="Transcript file, or - for stdin")
    p.add_argument("--date", type=dt.date.fromisoformat, default=dt.date.today(), help="Meeting date, for 'Friday' or 'tomorrow'")
    p.add_argument("--title", default="Meeting")
    p.add_argument("--csv", type=Path, help="Also write the tasks to this CSV")
    a = p.parse_args(argv)
    text = sys.stdin.read() if a.transcript == "-" else Path(a.transcript).read_text(encoding="utf-8")
    r = extract(text, a.date)
    print(json.dumps(r, indent=2, default=str) if a.json else report(r, a.title))
    if a.csv:
        with a.csv.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["task", "owner", "due", "said_by"])
            for t in r["tasks"]:
                w.writerow([t["task"], t["owner"], t["due"] or "", t["said_by"]])
        print(f"Wrote {len(r['tasks'])} tasks to {a.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
