"""Turn scattered reviewer feedback into a rubric.

Reads a CSV of feedback (date, asset_type, asset_id, reviewer, verdict, comment),
tags each comment with themes from themes.json, and writes:
  - rubric.md    a readable rubric per asset type, with real examples
  - rubric.json  the same rules in a form review_draft.py can check against

A theme becomes a rule once it shows up in --min-count comments (default 3).
Phrases a reviewer asked to remove ("Remove "organic"") go on a never-say list.

Usage:
    python rubric_builder.py sample_data/feedback.csv --out out/
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEVER_SAY_RE = re.compile(
    r"(?:remove|never say|don't say|do not say|avoid|drop)\s+[\"“']([^\"”']{2,60})[\"”']",
    re.IGNORECASE,
)


def load_themes(path: Path = HERE / "themes.json") -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def tag_comment(comment: str, themes: dict) -> list[str]:
    text = comment.lower()
    return [name for name, theme in themes.items() if any(k in text for k in theme["keywords"])]


def extract_never_say(comment: str) -> list[str]:
    return [m.strip().lower() for m in NEVER_SAY_RE.findall(comment)]


def read_feedback(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    required = {"date", "asset_type", "asset_id", "reviewer", "verdict", "comment"}
    missing = required - set(rows[0].keys() if rows else [])
    if missing:
        raise ValueError(f"Feedback CSV is missing columns: {', '.join(sorted(missing))}")
    return rows


def build_rubric(rows: list[dict], themes: dict, min_count: int = 3) -> dict:
    by_type: dict[str, dict] = defaultdict(lambda: {"total": 0, "sent_back": 0, "tags": Counter(), "examples": defaultdict(list)})
    never_say: dict[str, dict] = {}
    untagged = []

    for row in rows:
        kind = row["asset_type"].strip() or "other"
        stats = by_type[kind]
        stats["total"] += 1
        if row["verdict"].strip().lower() != "sent_back":
            continue
        stats["sent_back"] += 1
        tags = tag_comment(row["comment"], themes)
        if not tags:
            untagged.append(row)
        for tag in tags:
            stats["tags"][tag] += 1
            # Keep (number of tags, text) so the clearest single-issue comments become the examples.
            stats["examples"][tag].append((len(tags), f"{row['asset_id']} ({row['reviewer']}, {row['date']}): {row['comment']}"))
        for phrase in extract_never_say(row["comment"]):
            never_say.setdefault(phrase, {"phrase": phrase, "source": f"{row['asset_id']}, {row['date']}"})

    rubric = {"min_count": min_count, "asset_types": {}, "never_say": list(never_say.values()), "untagged": len(untagged)}
    for kind, stats in sorted(by_type.items()):
        rules = []
        for tag, count in stats["tags"].most_common():
            if count < min_count:
                continue
            examples = [text for _, text in sorted(stats["examples"][tag], key=lambda e: e[0])[:2]]
            rule = {"tag": tag, "rule": themes[tag]["rule"], "count": count, "examples": examples}
            if "check" in themes[tag]:
                rule["check"] = themes[tag]["check"]
            rules.append(rule)
        watch = [{"tag": t, "count": c} for t, c in stats["tags"].most_common() if c < min_count]
        rubric["asset_types"][kind] = {
            "reviewed": stats["total"],
            "sent_back": stats["sent_back"],
            "sent_back_rate": round(stats["sent_back"] / stats["total"], 2) if stats["total"] else 0,
            "rules": rules,
            "watch_list": watch,
        }
    # Rules that recur across all asset types combined also apply everywhere.
    overall = Counter()
    for stats in by_type.values():
        overall.update(stats["tags"])
    rubric["all_assets"] = [
        {"tag": t, "rule": themes[t]["rule"], "count": c, **({"check": themes[t]["check"]} if "check" in themes[t] else {})}
        for t, c in overall.most_common() if c >= min_count
    ]
    return rubric


def to_markdown(rubric: dict) -> str:
    lines = ["# Rubric", "", f"Built from reviewer feedback. A theme becomes a rule after {rubric['min_count']} or more comments.", ""]
    lines += ["## Rules for every asset", ""]
    for r in rubric["all_assets"]:
        lines.append(f"- **[{r['tag']}]** {r['rule']} _(raised {r['count']} times)_")
    for kind, data in rubric["asset_types"].items():
        title = kind.replace("_", " ").title()
        lines += ["", f"## {title}", "", f"{data['sent_back']} of {data['reviewed']} drafts sent back ({int(data['sent_back_rate'] * 100)}%).", ""]
        if data["rules"]:
            for r in data["rules"]:
                lines.append(f"- **[{r['tag']}]** {r['rule']} _(raised {r['count']} times)_")
                for ex in r["examples"]:
                    lines.append(f"    - {ex}")
        else:
            lines.append("- No theme has reached the threshold yet.")
        if data["watch_list"]:
            watch = ", ".join(f"{w['tag']} ({w['count']})" for w in data["watch_list"])
            lines += ["", f"Watch list (not yet rules): {watch}"]
    if rubric["never_say"]:
        lines += ["", "## Never say", ""]
        for item in rubric["never_say"]:
            lines.append(f"- \"{item['phrase']}\" ({item['source']})")
    if rubric["untagged"]:
        lines += ["", f"{rubric['untagged']} sent-back comment(s) matched no theme. Add keywords to themes.json to catch them."]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("feedback_csv", type=Path)
    parser.add_argument("--out", type=Path, default=Path("out"))
    parser.add_argument("--min-count", type=int, default=3)
    parser.add_argument("--themes", type=Path, default=HERE / "themes.json")
    args = parser.parse_args(argv)

    rubric = build_rubric(read_feedback(args.feedback_csv), load_themes(args.themes), args.min_count)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "rubric.json").write_text(json.dumps(rubric, indent=2), encoding="utf-8")
    (args.out / "rubric.md").write_text(to_markdown(rubric), encoding="utf-8")
    n_rules = sum(len(d["rules"]) for d in rubric["asset_types"].values())
    print(f"Wrote {args.out / 'rubric.md'} and rubric.json: {n_rules} asset rules, "
          f"{len(rubric['all_assets'])} rules for every asset, {len(rubric['never_say'])} never-say phrases.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
