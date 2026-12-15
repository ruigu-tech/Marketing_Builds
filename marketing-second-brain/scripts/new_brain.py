"""Create a new second brain from the template.

Usage:
    python scripts/new_brain.py "Project name" ./output-folder
"""
import argparse
import datetime as dt
import shutil
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "brain"


def create_brain(project: str, target: Path, today: str | None = None) -> Path:
    if target.exists() and any(target.iterdir()):
        raise FileExistsError(f"{target} already exists and is not empty")
    today = today or dt.date.today().isoformat()
    shutil.copytree(TEMPLATE, target, dirs_exist_ok=True)
    for path in target.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        text = text.replace("{{PROJECT}}", project).replace("{{DATE}}", today)
        path.write_text(text, encoding="utf-8")
    return target


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", help="Project name, e.g. 'Northwind Coffee launch'")
    parser.add_argument("target", type=Path, help="Folder to create")
    args = parser.parse_args(argv)
    try:
        path = create_brain(args.project, args.target)
    except FileExistsError as err:
        print(err, file=sys.stderr)
        return 1
    print(f"Created brain for '{args.project}' at {path}")
    print("Next: fill in 01_source-of-truth/source-of-truth.md and the decision owners in 00_README.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
