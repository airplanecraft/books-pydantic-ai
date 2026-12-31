"""Check the four worked exercises in separate interpreters.
Book: Chapter 2, section 2.4
Run: python -m unittest discover -s tests
"""
from pathlib import Path
import subprocess
import sys
import unittest


class References(unittest.TestCase):
    def test_worked_examples(self):
        expected = {
            "ch01/solutions/change.py": [
                "{'user': 'P7', 'reply': 'ready'}",
                "{'user': 'P07', 'reply': 'ready'}",
            ],
            "ch01/solutions/parcels.py": ["D3", "D8", "D3", "D8", "No matching request."],
            "ch02/solutions/count.py": [
                "absent 1", "zero 0", "null int_type", "quoted int_type"
            ],
            "ch02/solutions/stock.py": [
                "unknown Dispatch None", "unknown Audit None",
                "absent Dispatch minutes missing", "absent Audit minutes missing",
                "note Dispatch 0", "note Audit dock extra_forbidden",
                "quoted Dispatch minutes int_type", "quoted Audit minutes int_type",
            ],
        }
        for path, lines in expected.items():
            with self.subTest(example=path):
                module = path.removesuffix(".py").replace("/", ".")
                completed = subprocess.run(
                    [sys.executable, "-B", "-m", module],
                    cwd=Path(__file__).resolve().parents[1],
                    text=True, capture_output=True, check=True,
                )
                self.assertEqual(completed.stdout.splitlines(), lines)
