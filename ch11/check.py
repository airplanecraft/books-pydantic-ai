"""Check a fresh catalog or the reader's retained request handler.
Book: Chapter 11, section 11.4
Run: python -m ch11.check --starter
"""
import argparse
import json
from pathlib import Path
from ch11.demo import visit
from ch11.desk import Desk, catalog
from ch11.task import retained


def check(handler):
    failed = False
    rows = json.loads((Path(__file__).parent / "starter/expected.json").read_text())
    for label, role, invoice, expected, reads in rows:
        desk = Desk.open()
        seen, _ = visit(desk, catalog())
        assert "billing_lookup" in seen[0]
        desk.data["roles"]["Ada"] = role
        result = handler(desk, invoice)
        print(label, result, desk.reads)
        failed |= (result != expected or desk.reads != [tuple(key) for key in reads])
    print("checks", "failed" if failed else "passed")
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    if parser.parse_args().starter:
        desk = Desk.open()
        assert desk.data["terms"]["posted"] and desk.permitted() and not desk.reads
        print("desk ready: selected I7, account blue, receipt reads 0")
    else:
        raise SystemExit(check(retained))
