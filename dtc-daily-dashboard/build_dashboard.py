"""Build a one-file HTML dashboard from the source CSVs.

Usage:
    python build_dashboard.py [--data sample_data] [--out dashboard.html] [--brand "Northwind Coffee"] [--target-mer 2.0]
"""
import argparse
import json
from pathlib import Path

import metrics

HERE = Path(__file__).resolve().parent
TEMPLATE = (HERE / "template.html").read_text(encoding="utf-8")


def payload(data_dir: Path, brand: str, targets: dict) -> dict:
    kpis = metrics.daily_kpis(metrics.load(data_dir))
    if len(kpis) < 14:
        raise ValueError("Need at least 14 days of data to compare this week with last week.")
    this_week, last_week = metrics.window(kpis, 7), metrics.window(kpis, 7, 7)
    return {
        "brand": brand,
        "targets": targets,
        "daily": kpis,
        "this_week": this_week,
        "last_week": last_week,
        "actions": metrics.next_actions(this_week, last_week, targets),
    }


def build(data_dir: Path, brand: str, targets: dict) -> str:
    return TEMPLATE.replace("__BRAND__", brand).replace("__DATA__", json.dumps(payload(data_dir, brand, targets)))


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--data", type=Path, default=HERE / "sample_data")
    p.add_argument("--out", type=Path, default=Path("dashboard.html"))
    p.add_argument("--brand", default="Northwind Coffee (sample data)")
    p.add_argument("--target-mer", type=float, default=metrics.DEFAULT_TARGETS["mer"])
    p.add_argument("--json", action="store_true", help="Print the computed KPIs and actions as JSON instead of writing HTML")
    a = p.parse_args(argv)
    targets = {**metrics.DEFAULT_TARGETS, "mer": a.target_mer}
    if a.json:
        print(json.dumps(payload(a.data, a.brand, targets), indent=2))
        return 0
    a.out.write_text(build(a.data, a.brand, targets), encoding="utf-8")
    print(f"Wrote {a.out}. Open it in a browser.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
