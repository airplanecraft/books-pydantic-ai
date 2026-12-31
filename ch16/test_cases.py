"""Prove incomplete reports and biased policies can be detected.
Book: Chapter 16, section 16.3
Run: python -m unittest ch16.test_cases
"""
import unittest
from ch16.lab import Dataset, all_hold, evaluate, inclusive, inspect_report, named_case, run_set


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.row = named_case("equal", {"requested": 20, "available": 20}, "review")
        self.key = {"equal": "review"}

    def test_empty(self):
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            inspect_report(evaluate([], inclusive), {})

    def test_missing_case(self):
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            inspect_report(evaluate([self.row], inclusive), dict(self.key, inside="review"))

    def test_no_assertion(self):
        report = Dataset(name="unchecked", cases=[self.row]).evaluate_sync(inclusive, progress=False)
        with self.assertRaisesRegex(ValueError, "missing"):
            inspect_report(report, self.key)

    def test_exception(self):
        def broken(row):
            raise RuntimeError("fixture fault")
        with self.assertRaisesRegex(ValueError, "execution"):
            inspect_report(evaluate([self.row], broken), self.key)

    def test_all_hold(self):
        results = run_set(all_hold, ("over", "inside", "equal"))
        self.assertEqual([passed for _, passed in results.values()], [True, False, False])

    def test_inclusive(self):
        self.assertTrue(all(passed for _, passed in run_set(inclusive, ("over", "inside", "equal")).values()))
