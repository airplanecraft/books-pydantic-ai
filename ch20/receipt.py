"""Inspect the saved handoff for a single anonymous run.
Book: Chapter 20, section 20.4
Run: python -m ch20.receipt D83
"""
import argparse
import json
from pathlib import Path


# region: inspect
def inspect(path, run):
    entries = json.loads(path.read_text())
    selected = [entry for entry in entries if entry["report"]["run"] == run]
    if not selected:
        raise SystemExit(f"No entries for {run}.")
    for entry in selected:
        print(json.dumps(entry, indent=2))
# endregion


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("run")
    parser.add_argument("--reference", action="store_true")
    args = parser.parse_args()
    filename = "reference.json" if args.reference else "handoff.json"
    path = Path("work/ch20") / filename
    if not path.is_file():
        raise SystemExit(f"Run the corresponding ch20.check first to create {path}.")
    inspect(path, args.run)
