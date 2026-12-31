"""Exercise chapter decisions against changed conditions.
Book: Chapter 4, section 4.4
Run: python -m unittest ch04.test_cases
"""
from contextlib import redirect_stdout
from io import StringIO
import unittest

from pydantic import ValidationError

from ch04.check import check
from ch04.dispatch_reference import decision
from ch04.solutions.profile import main
from ch04.solutions.returns import review


class Cases(unittest.TestCase):
    def test_reference(self):
        with redirect_stdout(StringIO()):
            check(decision)

    def test_wrong_decisions(self):
        for wrong in (lambda source, draft: "match", lambda source, draft: "hold",
                      lambda source, draft: "match" if draft.dock == 3 else "hold"):
            with self.assertRaises(SystemExit), redirect_stdout(StringIO()):
                check(wrong)

    def test_two_fields(self):
        original = {"item": "N05", "warehouse": "Q"}
        self.assertEqual(review(original, original), "match")
        self.assertEqual(review(original, original | {"item": "N5"}), "hold item")
        self.assertEqual(review(original, original | {"warehouse": "Z"}), "hold warehouse")
        with self.assertRaises(ValidationError):
            review(original, original | {"warehouse": 0})

    def test_no_tool_support(self):
        with redirect_stdout(StringIO()):
            main()
