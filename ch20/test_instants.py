"""Check observation offsets and local date ambiguity after completing the lab.
Book: Chapter 20, section 20.4
Run: python -m unittest ch20.test_instants
"""
import unittest
from ch20.interfaces import Calendar, fixture
from ch20.solutions.scheduling import assess


class ObservationTests(unittest.TestCase):
    def setUp(self):
        self.request = fixture("request.json")
        self.dates = fixture("dates.json")
        self.port = Calendar("WEST", "spring-a")

    def check_result(self, reason, reads):
        result = assess(self.request, self.dates, self.port)
        self.assertEqual(result["reason"], reason)
        self.assertEqual(len(self.port.access), reads)

    def test_equivalent_offset(self):
        self.request["observed_at"] = "2024-01-01T00:30:00+01:00"
        self.check_result("open", 1)

    def test_one_minute_early(self):
        self.request["observed_at"] = "2023-12-31T23:29:00Z"
        self.check_result("confirmation_mismatch", 0)

    def test_ambiguous_local_date(self):
        today = self.dates["local_today"]["WEST"]
        days = self.dates["days"]
        days.append(next(row for row in days if row[0] == today))
        self.check_result("confirmation_mismatch", 0)
