"""Check closure on exhaustion, interruption and voluntary early exit.
Book: Chapter 12, section 12.4
Run: python -m unittest ch12.test_cases
"""
from contextlib import aclosing
from unittest import IsolatedAsyncioTestCase

from ch12.lab import Attempt, help_agent, read_help


class StreamTests(IsolatedAsyncioTestCase):
    async def test_success_and_interruption(self):
        for stop, records in [(None, ["A B"]), (1, []), (2, [])]:
            attempt = await read_help(("A", " B"), stop_after=stop)
            self.assertEqual(attempt.completed, records)
            self.assertEqual(attempt.interrupted, stop is not None)
            self.assertTrue(attempt.closed)

    async def test_reader_leaves_after_first_delta(self):
        attempt = Attempt()
        agent = help_agent(attempt, ("A", " B"), None)
        async with agent.run_stream("Show help") as reply:
            async with aclosing(reply.stream_text(delta=True, debounce_by=None)) as texts:
                async for text in texts:
                    self.assertEqual(text, "A")
                    break
        self.assertTrue(attempt.closed)
        self.assertFalse(attempt.completed)
