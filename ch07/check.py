"""Exercise the selected invoice boundary and the reader's message selector.
Book: Chapter 7, section 7.4
Run: python -m ch07.check --starter
"""
import argparse
import json
from pathlib import Path
from pydantic_ai.messages import ModelRequest, ToolReturnPart

from ch07.demo import variants
from ch07.lab import balance, desk, run
from ch07.task import current_balance


def check(starter):
    expected = json.loads(Path(__file__).with_name("expected.json").read_text())
    for label, selected, arg in (("argument mismatch","I7","I9"),("selected but missing","I9","I9"),("found","I7","I7")):
        store = desk(selected)
        result, _ = run(store,"lookup",{"invoice":arg})
        assert [list(key) for key in store.reads] == expected[label], label
    print("three read logs match expected.json")
    messages = result.new_messages()
    selector = balance if starter else current_balance
    for label, extras in variants():
        observed = selector(messages + extras, "lookup", "c7")
        target = None if label == "duplicate" else 4000
        if observed != target:
            raise SystemExit(f"{label}: expected {target}, got {observed}")
    assert selector(messages[:2], "lookup", "c7") is None
    for status, amount, outcome, target in [("found",0,"success",0),("found",99,"failed",None),
                                             ("unavailable",99,"success",None),("found",True,"success",None)]:
        reply = ToolReturnPart("lookup", {"status":status,"available_cents":amount},tool_call_id="c7", outcome=outcome)
        assert selector(messages[:2] + [ModelRequest(parts=[reply])],"lookup","c7") == target
    print("current-run evidence checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    check(parser.parse_args().starter)
