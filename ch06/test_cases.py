"""Check repeated account names, missing values, and changed catalogs.
Book: Chapter 6, section 6.4
Run: python -m unittest ch06.test_cases
"""
from contextlib import redirect_stdout
from dataclasses import FrozenInstanceError
from io import StringIO
import unittest

from .check import check
from .desk import Desk, Repository
from .solutions.borrow import compare
from .solutions.shelves import collect


class AccountTests(unittest.TestCase):
    def test_scoped_callback(self):
        with redirect_stdout(StringIO()):
            check()

    def test_frozen_selection_and_private_rows(self):
        rows = {("desk", "X"): 7}
        desk = Desk("desk", "X", Repository(rows))
        rows[("desk", "X")] = 12
        with self.assertRaises(FrozenInstanceError):
            desk.account = "other"
        self.assertEqual(desk.repository.lookup(desk.account, desk.invoice), 7)

    def test_changed_nonkey_and_absence(self):
        for east in (8, 13):
            counts, reads = collect({("east", "S2"): east, ("west", "S2"): 0},
                                    ["west", "north", "east"])
            self.assertEqual(counts, [0, None, east])
            self.assertEqual(reads, [("west", "S2"), ("north", "S2"), ("east", "S2")])

    def test_independent_catalogs(self):
        current, replacement = Repository({("town", "L3"): 75}), Repository({})
        result = StringIO()
        with redirect_stdout(result):
            compare(current, replacement)
        self.assertEqual(result.getvalue().splitlines()[:3],
                         ["Selected balance in cents: 75.", "Selected balance unavailable.",
                          "Selected balance in cents: 75."])
        self.assertEqual(current.reads, [("town", "L3")] * 2)
        self.assertEqual(replacement.reads, [("town", "L3")])
