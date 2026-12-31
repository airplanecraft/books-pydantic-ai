"""Run numbered local ledger comparisons.
Book: Chapter 9, section 9.1
Run: python -m ch09.demo 1
"""
import argparse

from ch09.lab import decide, fixture, import_row


def money(cents):
    return f"{cents} (${cents // 100}.{cents % 100:02})"


def demo(section):
    row = import_row(fixture())
    if section == 1:
        for field in ("face", "paid", "credit", "refunded"):
            print(field, money(getattr(row, field)))
        print("remaining", money(row.paid - row.refunded))
        for changes in ({"refunded": 3100}, {"credit": 9100}):
            try:
                import_row(fixture(**changes))
            except ValueError as error:
                print("import rejected:", error)
    elif section == 2:
        cases = {"age two": [row], "age three": [import_row(fixture(observed=47))],
                 "future": [import_row(fixture(observed=51))], "absent": [],
                 "two matches": [row, row], "no tick": [import_row(fixture(observed=None))],
                 "other calendar": [import_row(fixture(calendar="desk-v2"))]}
        for label, rows in cases.items():
            print(label, decide(rows, 2000))
    elif section == 3:
        for changes, request in (({"credit": 8000, "refunded": 0}, 2000),
                                 ({}, 2000), ({}, 4000), ({"refunded": 3000}, 1)):
            record = import_row(fixture(**changes))
            print("paid", record.paid, "credit", record.credit, "refunded", record.refunded,
                  "request", request, decide([record], request))
    else:
        for paid in (0, 4000, 12000):
            record = import_row(fixture(paid=paid, credit=12000-paid, refunded=0))
            for request in sorted({4000, max(1, paid), paid+1}):
                print("paid", paid, "request", request, decide([record], request))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    demo(parser.parse_args().section)
