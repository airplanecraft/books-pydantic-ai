"""Check transfer cases and guard against plausible incorrect implementations.
Book: Chapter 3, section 3.4
Run: python -m unittest ch03.test_cases
"""
import unittest
from contextlib import redirect_stdout
from io import StringIO

from ch03.lab import Desk, QUESTION
from ch03.solutions import archive, dispatch


class TestDesk(unittest.TestCase):
    def test_delivery(self):
        desk = Desk()
        for setting in (0.0, 0.7):
            self.assertEqual(desk.route("local", QUESTION, setting), "recorded")
        self.assertEqual(desk.receipts, [
            ("Identify the packet.", QUESTION, temp) for temp in (0.0, 0.7)
        ])

    def test_routing(self):
        desk = Desk()
        for value in (QUESTION, {"code": "P09"}):
            for setting in ("", "other"):
                self.assertEqual(desk.route(setting, value), "configuration required")
        self.assertEqual(desk.route("local", {"code": "P09"}), "P09")
        self.assertEqual(desk.receipts, [])

    def test_transfer(self):
        with redirect_stdout(StringIO()):
            dispatch.main()
            archive.verify(archive.archive)
            with self.assertRaises(AssertionError):
                archive.verify(lambda desk, provider, item: desk.route(provider, item))
