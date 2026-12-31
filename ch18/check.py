"""Compare local observations with an independent answer file.
Book: Chapter 18, section 18.4
Run: python -m ch18.check
"""
import argparse
import json
from pathlib import Path

from ch18.lab import FAULT_MARK, PROMPT_MARK, collect, configure, contains, select_run, tool_link


def check(starter=False):
    directory = Path(__file__).parent / "starter"
    cases = json.loads((directory / "cases.json").read_text())
    expected = json.loads((directory / "expected.json").read_text())
    assert cases.keys() == expected.keys() and len(cases) == 4
    if starter:
        print("ready:", ", ".join(cases))
        return
    store = configure()
    for name, mode in cases.items():
        spans, rows = collect(store, mode)
        tool, _ = tool_link(spans)
        public = select_run(rows, 41)
        assert public[0] == "start" and len(public) == 2
        assert PROMPT_MARK not in repr(public) and FAULT_MARK not in repr(public)
        observed = [tool.status.status_code.name, contains(spans, PROMPT_MARK),
                    contains(spans, FAULT_MARK), public[-1]]
        assert observed == expected[name], name
        assert all(FAULT_MARK not in str(s.attributes) for s in spans)
        marked_exception = any(
            event.name == "exception" and FAULT_MARK in str(event.attributes)
            for span in spans for event in span.events
        )
        assert marked_exception == (mode == "legacy"), name
        print(name, "PASS")
    store.clear()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    check(parser.parse_args().starter)
