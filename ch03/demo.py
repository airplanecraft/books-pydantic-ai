"""Show one experiment with a fresh local desk.
Book: Chapter 3, section 3.1
Run: python -m ch03.demo 1
"""
import argparse
import sys

from ch03.lab import Desk, QUESTION


def run(section):
    attempts = []

    def observe_network(event, args):
        if event == "socket.connect" and isinstance(args[1], tuple):
            if args[1][0] not in ("127.0.0.1", "::1"):
                attempts.append(event)

    sys.addaudithook(observe_network)
    desk = Desk()
    trials = {
        1: [("local", QUESTION, 0.0)],
        2: [("local", QUESTION, 0.0), ("local", QUESTION, 0.7)],
        3: [("", QUESTION, 0.0), ("local", QUESTION, 0.0)],
        4: [("local", {"code": "P07"}, 0.0), ("local", QUESTION, 0.0)],
    }
    for provider, value, setting in trials[section]:
        before = len(desk.receipts)
        connections = len(attempts)
        reply = desk.route(provider, value, setting)
        print(f"provider={provider!r} input={value!r}")
        print(f"result={reply} local_calls={len(desk.receipts)-before} "
              f"external_connections={len(attempts)-connections}")
        for instruction, user, temperature in desk.receipts[before:]:
            print(f"instructions={instruction}")
            print(f"user={user}")
            print(f"temperature={temperature}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    run(parser.parse_args().section)
