"""Check the independent starting point.
Book: Chapter 13, section 13.1
Run: python -m ch13.check --starter
"""
import argparse

from ch13.lab import SLIP, WORDS, SENSES, prepare

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true", required=True)
    parser.parse_args()
    simple = prepare(dict(SLIP, term="credit"), WORDS)
    before = prepare(SLIP, WORDS)
    after = prepare(SLIP, {**WORDS, **SENSES}, delegate=False)
    failed = prepare(SLIP, WORDS, fail=True)
    assert simple.child == [] and len(simple.parent) == 1
    assert before.child == ["reserve"] and len(before.parent) == 1
    assert after.output == before.output and after.child == [] and len(after.parent) == 1
    assert failed.child == ["reserve"] and failed.parent == []
    assert failed.output == "review: glossary unavailable"
    print("PASS: known term, narrow request, child failure, restored glossary")
