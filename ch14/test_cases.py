"""Verify each stage with real child processes.
Book: Chapter 14, section 14.4
Run: python -m unittest ch14.test_cases
"""
import io
import unittest
from contextlib import redirect_stdout
from ch14.lab import SERVER, inspect, local_lookup


class LocalGlossary(unittest.IsolatedAsyncioTestCase):
    async def observe(self, *args, **kwargs):
        stream = io.StringIO()
        with redirect_stdout(stream):
            await inspect(*args, **kwargs)
        return stream.getvalue().splitlines()

    async def test_discovery_does_not_execute(self):
        lines = await self.observe(call=False)
        self.assertIn("available: term", lines)
        self.assertIn("server calls: []", lines)
        self.assertIn("server shutdown marker: True", lines)

    async def test_known_and_unknown_words(self):
        for word in ("posted", "held", "scheduled"):
            lines = await self.observe(word=word)
            self.assertIn("answer: " + local_lookup(word), lines)
            self.assertIn("separate process: True", lines)
            self.assertIn("server calls: " + repr(["served " + word]), lines)

    async def test_bad_path_fails_before_connection(self):
        lines = await self.observe(SERVER.with_name("missing_server.py"))
        self.assertEqual(lines, ["connected: no",
                               "diagnostic: Python could not open the named server file"])
