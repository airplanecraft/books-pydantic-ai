"""Print stable observations from one local experiment.
Book: Chapter 18, section 18.1
Run: python -m ch18.demo 1
"""
import argparse

from ch18 import attempts
from ch18.lab import Event, FAULT_MARK, PROMPT_MARK, collect, configure, contains, select_run, tool_link


def demo(step):
    if step == 1:
        rows = [(41, Event.START), (42, Event.START),
                (42, Event.FOUND), (41, Event.UNAVAILABLE)]
        for number in (41, 42):
            print(number, *select_run(rows, number))
        return
    store = configure()
    spans, rows = collect(store, {2: "ok", 3: "safe", 4: "marked"}[step])
    tool, parent = tool_link(spans)
    print("tool=lookup", "status=" + tool.status.status_code.name)
    print("parent=" + parent.name, "same trace=True")
    print("prompt marker present:", contains(spans, PROMPT_MARK))
    if step == 4:
        print("agent exception marker present:", contains(spans, FAULT_MARK))
        spans, rows = collect(store, "legacy")
        leaked = contains(spans, FAULT_MARK)
        assert leaked
        print("diagnostic exception marker present:", leaked)
        print("full trace withheld")
        print(41, *select_run(rows, 41))
        store.clear()
    print("outbound attempts:", len(attempts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("step", type=int, choices=range(1, 5))
    demo(parser.parse_args().step)
