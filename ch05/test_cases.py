"""Test refusals, changed offers, zero counts and reference decisions.
Book: Chapter 5, section 5.4
Run: python -m unittest ch05.test_cases
"""
import unittest

from .check import CASES
from .gate import Choice, Desk, Draft, candidates, capture, starter
from .reference import follow_up


class Cases(unittest.TestCase):
    def test_choices(self):
        draft = starter()
        for option, expected in (("by", 3), ("to", 2), ("none", None)):
            result = capture(draft, "v1", Choice("e", "v1", option))
            self.assertEqual(result.target if result else None, expected)
        self.assertIsNone(capture(draft, "v1", None))
        self.assertIsNone(capture(draft, "v2", Choice("e", "v1", "by")))

    def test_changed_inputs(self):
        draft = starter().model_dump()
        for update in ({"number": None}, {"intent": "question"}, {"quoted_cents": None}):
            row = Draft.model_validate(draft | update)
            self.assertIsNone(capture(row, "v", Choice("e", "v", "to")))
        row = Draft.model_validate(draft | {"number": 8})
        self.assertEqual(candidates(row), {"to": 8})

    def test_form(self):
        desk = Desk()
        for count in ("0", False, -1):
            self.assertIsNone(desk.submit_form(starter(), "submit", count))
        self.assertEqual(desk.submit_form(starter(), "submit", 0).target, 0)
        self.assertEqual((desk.model_calls, desk.invoice_reads), (0, 0))

    def test_reference(self):
        for option, cents, expected in CASES:
            self.assertEqual(follow_up(option, cents), expected)
