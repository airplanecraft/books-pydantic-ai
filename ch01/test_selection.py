"""Check wrong selection strategies and the exact handoff contract.
Book: Chapter 1, section 1.4
Run: python -m unittest ch01.test_selection
"""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from .check import verify
from .solution import choose


class SelectionTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.directory = Path(temporary.name)
        self.records = [{"user": value, "reply": "ready"} for value in ["P8", "P07"]]
        self.request = {"code": "P07", "source": "exercise", "schema_version": 1}
        (self.directory / "records.json").write_text(json.dumps(self.records))
        self.write_request(self.request)

    def write_request(self, request: dict) -> None:
        (self.directory / "request.json").write_text(json.dumps(request))

    def test_valid_selector(self) -> None:
        with patch("ch01.check.choose", choose):
            verify(self.directory)

    def test_position_and_fixed_target(self) -> None:
        for selector in [lambda rows, target: rows[-1],
                         lambda rows, target: choose(rows, "P07")]:
            with patch("ch01.check.choose", selector), self.assertRaises(ValueError):
                verify(self.directory)

    def test_fabricated_reply_and_absent_fallback(self) -> None:
        def copied_target(rows, target):
            return {"user": target, "reply": "ready"}

        def first_on_miss(rows, target):
            try:
                return choose(rows, target)
            except ValueError:
                return rows[0]

        for selector in [copied_target, first_on_miss]:
            with patch("ch01.check.choose", selector), self.assertRaises(ValueError):
                verify(self.directory)

    def test_invalid_contracts(self) -> None:
        for update in [{"schema_version": True}, {"schema_version": 1.0},
                       {"code": "P7"}, {"source": "starter"}, {"reply": "ready"}]:
            self.write_request(self.request | update)
            with self.assertRaises(ValueError):
                verify(self.directory)

    def test_no_match(self) -> None:
        with self.assertRaises(ValueError):
            choose(self.records, "P7")

    def test_missing_file(self) -> None:
        (self.directory / "records.json").unlink()
        with self.assertRaises(FileNotFoundError):
            verify(self.directory)


if __name__ == "__main__":
    unittest.main()
