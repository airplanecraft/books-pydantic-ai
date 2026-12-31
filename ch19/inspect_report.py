"""Find one failed case and inspect the fields released to the reviewer.
Book: Chapter 19, section 19.4
Run: python -m ch19.inspect_report B09
"""
import argparse
import json
from pathlib import Path


def inspect(folder, case):
    allowed = {"run", "confirmation_version", "evidence_version", "disposition", "reason", "reads", "budget"}
    row = json.loads((folder / f"{case}.json").read_text())
    assert set(row) == allowed and set(row["budget"]) == {"requests", "limit", "within"}
    assert row["run"] == case
    print(json.dumps(row, sort_keys=True))
    trace = json.loads((folder / "stages.json").read_text())
    event, = [event for event in trace if event["run"] == case]
    print("stages:", " > ".join(event["stages"]), "reason:", event["reason"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("case", choices=[f"B{i:02d}" for i in range(1,15)])
    inspect(Path("work/ch19"), parser.parse_args().case)
