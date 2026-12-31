"""Compare a completed project with the acceptance cases.
Book: Chapter 19, section 19.4
Run: python -m ch19.solutions.billing
"""
import json
from pathlib import Path

from ch19.interfaces import consult


def import_ledger(rows):
    keys = set()
    for row in rows:
        for field in ("paid", "refunded", "credit", "face", "version", "expires"):
            if type(row.get(field)) is not int or row[field] < 0:
                raise ValueError("invalid integer")
        if (row.get("currency") != "USD" or row["refunded"] > row["paid"]
                or row["paid"] + row["credit"] > row["face"]):
            raise ValueError("contradictory ledger")
        key = (row.get("account"), row.get("invoice"))
        if any(not isinstance(v, str) or not v for v in key) or key in keys:
            raise ValueError("invalid key")
        keys.add(key)
    return rows


def decide(desk, ledger, contract, current, confirmed):
    if confirmed != current or confirmed is None:
        return "ask", "confirmation", None
    if not desk.permitted:
        return "blocked", "permission", None
    if current.action not in ("refund", "seats") or type(current.quantity) is not int:
        return "ask", "unsupported", None
    money = current.action == "refund"
    rows, column = (ledger, "invoice") if money else ([contract], "subscription")
    row = consult(desk, rows, current.resource, column)
    if row is None:
        return "unavailable", "scoped_miss", None
    v = row["version"]
    if row["expires"] <= desk.day:
        return "unavailable", "expired", v
    if money:
        if row["paid"] + row["credit"] < row["face"]:
            return "manual_review", "unsettled", v
        balance = row["paid"] - row["refunded"]
        if balance == 0:
            return "blocked", "zero_balance", v
        if not 0 < current.quantity <= balance:
            return "blocked", "outside_balance", v
    elif not row["minimum"] <= current.quantity <= row["maximum"]:
        return "blocked", "outside_contract", v
    return "eligible_for_review", "within_limit", v


def deliver(directory, case_id, report):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{case_id}.json"
    if target.exists():
        if json.loads(target.read_text()) != report:
            raise ValueError("case ID already has different evidence")
    else:
        target.write_text(json.dumps(report, indent=2) + "\n")
    return target


if __name__ == "__main__":
    import sys
    from ch19.check import exercise
    exercise(sys.modules[__name__], Path("work/ch19"))
