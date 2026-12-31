"""Check boundary counts and the recovery path with changed evidence.
Book: Chapter 17, section 17.4
Run: python -m unittest ch17.test_cases
"""
import unittest
from ch17.check import check
from ch17.store import deliver, open_store


class BudgetTests(unittest.TestCase):
    def test_matrix(self):
        check()

    def test_fresh_read_and_unique_report(self):
        db = open_store(":memory:")
        self.addCleanup(db.close)
        self.assertEqual(deliver(db, "x", timeout=True)[:2], ("timeout", ["P07"]))
        self.assertEqual(deliver(db, "x", balance=2000)[:2], ("business_stop", ["P07"]))
        self.assertEqual(deliver(db, "x")[:2], ("ready", ["P07"]))
        self.assertEqual(deliver(db, "x", balance=0)[:2], ("already_complete", []))
        self.assertEqual(db.execute("SELECT count(*) FROM reports").fetchone(), (1,))
