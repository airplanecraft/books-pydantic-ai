"""Run one numbered offline experiment.
Book: Chapter 17, section 17.1
Run: python -m ch17.demo 1
"""
import argparse
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory

from ch17.lab import run_case
from ch17.store import deliver, open_store


def run(section):
    if section == 1:
        run = run_case(2)
        rate = Decimal("0.003")
        print(f"usage.requests={run.requests} adapter_calls={run.calls}")
        print(f"assumed_USD_per_request={rate} estimated_USD={rate * run.requests}")
    elif section == 2:
        print("case cap requests reads proposals reports")
        for case, cap in (("A", 2), ("A", 1), ("B", 2), ("B", 3)):
            run = run_case(cap, wrong=case == "B")
            print(case, cap, run.requests, len(run.reads), len(run.proposals), len(run.reports))
    elif section == 3:
        for label, flags in (("correct", {"wrong": True}), ("slow", {"timeout": True}),
                             ("low", {"balance": 2000})):
            run = run_case(3, **flags)
            print(label, run.status, "calls", run.calls, "keys", run.reads,
                  "proposals", run.proposals, "reports", len(run.reports))
    else:
        with TemporaryDirectory() as root:
            for timeout in (True, False, False):
                db = open_store(Path(root) / "reports.db")
                try:
                    status, keys, decision = deliver(db, "R17", timeout=timeout)
                    state, = db.execute("SELECT status FROM requests").fetchone()
                    count, = db.execute("SELECT count(*) FROM reports").fetchone()
                    print("R17", status, "keys", keys, "state", state, "reports", count, decision)
                finally:
                    db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    run(parser.parse_args().section)
