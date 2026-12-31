"""Check reference answers and the chapter handoff failures.
Book: Chapter 2, section 2.4
Run: python -m unittest ch02.test_cases
"""
import json
import tempfile
import unittest
from contextlib import chdir, redirect_stdout
from io import StringIO
from pathlib import Path

from ch02.check import check
from ch02.demo import read_handoff
from ch02.stock_reference import Stock
from ch02.solutions.stock import Dispatch, Audit
from pydantic import ValidationError
from ch02.solutions.count import Booking


class Cases(unittest.TestCase):
    def test_stock(self) -> None:
        with redirect_stdout(StringIO()):
            check(Stock)

    def test_reservation(self) -> None:
        self.assertEqual(Booking(booking="B9").guests, 1)
        self.assertEqual(Booking(booking="B9", guests=0).guests, 0)
        for value in (None, "1"):
            with self.assertRaises(ValidationError):
                Booking(booking="B9", guests=value)

    def test_delivery(self) -> None:
        for desk in (Dispatch, Audit):
            self.assertIsNone(desk(parcel="D1", minutes=None).minutes)
            self.assertEqual(desk(parcel="D1", minutes=0).minutes, 0)
            for fields in ({}, {"minutes": "0"}):
                with self.assertRaises(ValidationError):
                    desk(parcel="D1", **fields)
        self.assertEqual(Dispatch(parcel="D1", minutes=0, dock="west").minutes, 0)
        with self.assertRaises(ValidationError):
            Audit(parcel="D1", minutes=0, dock="west")

    def test_invalid_handoff(self) -> None:
        valid = {"code": "P07", "source": "exercise", "schema_version": 1}
        with tempfile.TemporaryDirectory() as directory, chdir(directory):
            self.assertRaises(SystemExit, read_handoff, False)
            path = Path("work/ch01/request.json")
            path.parent.mkdir(parents=True)
            for change in ({"code": "P7"}, {"source": "starter"}, {"schema_version": True},
                           {"schema_version": 1.0}, {"schema_version": 2}, {"extra": 1}):
                path.write_text(json.dumps(valid | change))
                self.assertRaises(SystemExit, read_handoff, False)
            path.write_text(json.dumps(valid))
            self.assertEqual(read_handoff(False), valid)
