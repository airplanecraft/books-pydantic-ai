"""Implement the three project interfaces and produce your report.
Book: Chapter 19, section 19.4
Run: python -m ch19.task
"""
# region: assignment
def import_ledger(rows):
    raise NotImplementedError("Validate the complete batch first.")


def decide(desk, ledger, contract, current, confirmed):
    raise NotImplementedError("Return (disposition, reason, evidence_version).")


def deliver(directory, case_id, report):
    raise NotImplementedError("Save one JSON report for each case ID.")
# endregion


if __name__ == "__main__":
    from ch19.check import exercise
    import sys
    from pathlib import Path

    exercise(sys.modules[__name__], Path("work/ch19"))
