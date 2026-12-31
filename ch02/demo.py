"""Run one numbered experiment against local Python values.
Book: Chapter 2, section 2.1
Run: python -m ch02.demo 1
"""
import argparse
import json
from pathlib import Path

from ch02.models import Charge, ClosedCharge, CountDue, CountLater, quantity_type
from ch02.report import inspect_record


def read_handoff(starter: bool) -> dict:
    path = Path("work/ch01/request.json")
    source = "exercise"
    if starter:
        path = Path(__file__).parent / "starter/request.json"
        source = "starter"
    expected = {"code": "P07", "source": source, "schema_version": 1}
    try:
        row = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as failure:
        raise SystemExit(f"Cannot read {path.name}. Repeat Section 1.4 or use --starter.") from failure
    if row != expected or type(row["schema_version"]) is not int:
        raise SystemExit("Unexpected handoff. Repeat Section 1.4 or use --starter.")
    return row


def run(section: int, starter: bool) -> None:
    if section == 1:
        row = read_handoff(starter)
        print(f"code={row['code']} source={row['source']} schema_version={row['schema_version']}")
        print("quoted quantity:", quantity_type("2"))
        print("unquoted quantity:", quantity_type(2))
    elif section == 2:
        for value in ("2", 2):
            row = {"code": "P07", "quantity": value}
            print(repr(value), inspect_record(Charge, row))
    elif section == 3:
        for label, fields in (("absent", {}), ("null", {"quantity": None}),
                              ("zero", {"quantity": 0}), ("quoted", {"quantity": "0"})):
            row = {"code": "P07", **fields}
            print(label, "due:", inspect_record(CountDue, row))
            print(label, "later:", inspect_record(CountLater, row))
    else:
        row = {"code": "P07", "quantity": 0, "quanity": 4}
        print("open:", inspect_record(Charge, row))
        print("closed:", inspect_record(ClosedCharge, row))
        del row["quanity"]
        print("repaired:", inspect_record(ClosedCharge, row))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    parser.add_argument("--starter", action="store_true")
    arguments = parser.parse_args()
    run(arguments.section, arguments.starter)
