"""Check a draft against a rubric before a human reviews it.

Runs the automatic checks (never-say phrases, price, proof, CTA, length) from
rubric.json and lists the rules that need a human or AI judgement.
With --llm and an ANTHROPIC_API_KEY, it also asks Claude to score every rule.

Usage:
    python review_draft.py out/rubric.json drafts/ad.txt --type ad
    python review_draft.py out/rubric.json drafts/ad.txt --type ad --llm
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path


def run_check(check: dict, text: str) -> tuple[bool, str]:
    kind = check["type"]
    if kind == "regex":
        ok = re.search(check["pattern"], text, re.IGNORECASE) is not None
        return ok, "found" if ok else "nothing matched"
    if kind == "any_of":
        low = text.lower()
        hits = [t for t in check["terms"] if t.lower() in low]
        return bool(hits), f"found: {', '.join(hits)}" if hits else "none of the expected words found"
    if kind == "max_words":
        n = len(text.split())
        return n <= check["value"], f"{n} words (limit {check['value']})"
    raise ValueError(f"Unknown check type: {kind}")


def review(rubric: dict, text: str, asset_type: str) -> list[dict]:
    results = []
    low = text.lower()
    for item in rubric.get("never_say", []):
        if re.search(r"\b" + re.escape(item["phrase"]) + r"\b", low):
            results.append({"tag": "never-say", "rule": f"Never say \"{item['phrase']}\"", "result": "fail",
                            "detail": f"\"{item['phrase']}\" is in the draft (banned after {item['source']})"})
    rules = {r["tag"]: r for r in rubric.get("all_assets", [])}
    for r in rubric.get("asset_types", {}).get(asset_type, {}).get("rules", []):
        rules[r["tag"]] = r
    for tag, r in rules.items():
        if "check" in r:
            ok, detail = run_check(r["check"], text)
            results.append({"tag": tag, "rule": r["rule"], "result": "pass" if ok else "fix", "detail": detail})
        else:
            results.append({"tag": tag, "rule": r["rule"], "result": "judge", "detail": "needs a human or --llm"})
    return results


def llm_review(rubric: dict, text: str, asset_type: str) -> str:
    try:
        import anthropic  # optional dependency
    except ImportError:
        return "Install the anthropic package (pip install anthropic) to use --llm."
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return "Set ANTHROPIC_API_KEY to use --llm."
    client = anthropic.Anthropic()
    prompt = (
        f"You review {asset_type} drafts. Score the draft against every rule: pass, fix or fail. "
        "For fix or fail, quote the line and suggest a rewrite. Reply as a markdown table "
        "(Rule | Result | Line | Rewrite), then one line: READY FOR HUMAN REVIEW or NEEDS ANOTHER DRAFT.\n\n"
        f"Rubric:\n{json.dumps(rubric, indent=1)}\n\nDraft:\n{text}"
    )
    msg = client.messages.create(model=os.environ.get("RUBRIC_MODEL", "claude-sonnet-5-5"), max_tokens=1500,
                                 messages=[{"role": "user", "content": prompt}])
    return "".join(block.text for block in msg.content if getattr(block, "type", "") == "text")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON instead of the report")
    parser.add_argument("rubric_json", type=Path)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--type", default="ad", help="Asset type as in the feedback CSV (ad, email, landing_page)")
    parser.add_argument("--llm", action="store_true", help="Also ask Claude to judge every rule")
    args = parser.parse_args(argv)

    rubric = json.loads(args.rubric_json.read_text(encoding="utf-8"))
    text = args.draft.read_text(encoding="utf-8")
    results = review(rubric, text, args.type)

    if args.json:
        print(json.dumps(results, indent=2))
        return 1 if any(r["result"] in ("fail", "fix") for r in results) else 0
    print(f"Review of {args.draft} ({args.type})\n")
    print(f"{'Result':<7} {'Tag':<10} Detail")
    for r in results:
        print(f"{r['result'].upper():<7} {r['tag']:<10} {r['detail']}")
    failing = [r for r in results if r["result"] in ("fail", "fix")]
    print("\n" + ("NEEDS ANOTHER DRAFT" if failing else "AUTOMATIC CHECKS PASSED: judge the remaining rules"))
    if args.llm:
        print("\n" + llm_review(rubric, text, args.type))
    return 1 if failing else 0


if __name__ == "__main__":
    sys.exit(main())
