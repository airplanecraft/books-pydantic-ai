"""Evaluate the cash remaining on a synthetic parking receipt.
Book: Chapter 19, section 19.4
Run: python -m ch19.solutions.parking
"""
from ch19.interfaces import fixture, Intent, Desk
from ch19.solutions.billing import import_ledger, decide

if __name__ == "__main__":
    base = dict(fixture("ledger.json")[0], invoice="P1", face=1000, paid=300, credit=700, refunded=100)
    request = Intent("refund","P1",200)
    for used in (100,101):
        rows = import_ledger([dict(base, refunded=used)])
        desk = Desk()
        status, reason, version = decide(desk, rows, {}, request, request)
        print(used, status, reason, version, desk.reads)
