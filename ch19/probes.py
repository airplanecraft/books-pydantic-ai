"""Demonstrate how to challenge a completed desk with one change at a time.
Book: Chapter 19, section 19.3
Run: python -m ch19.probes import
"""
import argparse
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

from ch19.interfaces import Desk, Intent, fixture
from ch19.solutions.billing import decide, deliver, import_ledger


# region: batch
def batch():
    rows = fixture("ledger.json")
    for label, change in [
        ("short payment", {"credit": 8000}),
        ("excess return", {"refunded": 3100}),
        ("extra credit", {"credit": 9001}),
        ("boolean cent", {"paid": True}),
    ]:
        candidate = [*rows, dict(rows[0], invoice="P4", **change)]
        try:
            accepted = import_ledger(candidate)
        except ValueError as error:
            print(label, "rejected:", error)
        else:
            print(label, "accepted rows:", len(accepted))
# endregion


# region: revision
def revision():
    original = Intent("refund", "R1", 4000)
    current = replace(original, quantity=2000, version=2)
    for confirmation in (original, None, current):
        desk = Desk()
        outcome = decide(desk, import_ledger(fixture("ledger.json")),
                         {}, current, confirmation)
        print("confirmation", confirmation.version if confirmation else None)
        print(" ", outcome, "reads", desk.reads, "requests", desk.requests)
# endregion


# region: limits
def limits():
    target = Intent("seats", "S1", 2)
    for minimum, day in [(2,12), (3,12), (3,13)]:
        contract = dict(fixture("contract.json"), minimum=minimum)
        desk = Desk(day=day)
        outcome = decide(desk, [], contract, target, target)
        print("minimum", minimum, "day", day)
        print(" ", outcome, "reads", desk.reads)
# endregion


# region: conflict
def conflict():
    with TemporaryDirectory() as temp:
        location = Path(temp)
        original = {"run": "test", "evidence_version": 8}
        path = deliver(location, "test", original)
        same = deliver(location, "test", original)
        print("same path", path == same)
        try:
            deliver(location, "test", dict(original, evidence_version=9))
        except ValueError as error:
            print("changed evidence:", error)
        print("retained", path.read_text().strip())
# endregion


if __name__ == "__main__":
    probes = {"import":batch, "revision":revision, "limits":limits, "conflict":conflict}
    parser = argparse.ArgumentParser()
    parser.add_argument("probe", choices=probes)
    probes[parser.parse_args().probe]()
