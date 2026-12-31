"""Run the transfer exercises from a clean lab root.
Book: Chapter 3, section 3.4
Run: python -m unittest discover -s tests
"""
import subprocess
import sys
import unittest
from pathlib import Path

EXAMPLES = [
    "ch03/solutions/dispatch.py",
    "ch03/solutions/archive.py",
    "ch04/solutions/returns.py",
    "ch04/solutions/profile.py",
    "ch05/solutions/rooms.py",
    "ch05/solutions/boxes.py",
    "ch06/solutions/shelves.py",
    "ch06/solutions/borrow.py",
    "ch07/solutions/library.py",
    "ch07/solutions/archive.py",
    "ch08/solutions/invoice.py",
    "ch08/solutions/amount.py",
    "ch09/solutions/deposit.py",
    "ch09/solutions/passbook.py",
    "ch10/solutions/archive.py",
    "ch10/solutions/meter.py",
    "ch11/solutions/transfer.py",
    "ch11/solutions/shelf.py",
    "ch12/solutions/captions.py",
    "ch12/solutions/archive.py",
    "ch13/solutions/archive.py",
    "ch13/solutions/dispatch.py",
    "ch14/solutions/index.py",
    "ch14/solutions/triage.py",
    "ch15/solutions/locker.py",
    "ch15/solutions/seats.py",
    "ch16/solutions/window.py",
    "ch16/solutions/holds.py",
    "ch17/solutions/freight.py",
    "ch17/solutions/recheck.py",
    "ch18/solutions/dispatch.py",
    "ch18/solutions/library.py",
    "ch19/solutions/parking.py",
    "ch19/solutions/studio.py",
    "ch20/solutions/scheduling.py",
    "ch20/solutions/clinic.py",
]


class Transfer(unittest.TestCase):
    def test_examples(self):
        for path in EXAMPLES:
            with self.subTest(example=path):
                name = path[:-3].replace("/", ".")
                subprocess.run([sys.executable, "-m", name], check=True,
                               cwd=Path(__file__).resolve().parents[1], timeout=45)
