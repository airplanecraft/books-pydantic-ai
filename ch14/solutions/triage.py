"""Separate a missing glossary entry from an unavailable glossary.
Book: Chapter 14, section 14.4
Run: python -m ch14.solutions.triage
"""
import asyncio
from ch14.lab import SERVER, inspect

async def main():
    await inspect(word="scheduled")
    await inspect(SERVER.with_name("retired_server.py"), word="scheduled")

if __name__ == "__main__":
    asyncio.run(main())
