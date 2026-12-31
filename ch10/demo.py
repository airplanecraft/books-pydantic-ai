"""Run a two-turn local experiment.
Book: Chapter 10, section 10.1
Run: python -m ch10.demo 1
"""
import argparse
from dataclasses import replace
from ch10.lab import amount, pair, prompts, select, starter, turn


def run(section):
    scope, data = starter()
    if section == 1:
        _, seen, _ = turn(scope, True, data["turns"][1], [], data["invoices"], "alone")
        print("alone:", seen)
        _, _, seen, _ = pair()
        print("continued:", seen)
    elif section == 2:
        first, _, _ = turn(scope, True, data["turns"][0], [], data["invoices"], "first")
        for field, value in [("same", None), ("account", "south"), ("ticket", "T5"),
                             ("invoice", "I8"), ("revision", 2), ("unconfirmed", None)]:
            current = replace(scope, **{field: value}) if value is not None else scope
            confirmed = field != "unconfirmed"
            history = select(scope, current, confirmed, first.all_messages())
            _, seen, reads = turn(current, confirmed, data["turns"][1], history, data["invoices"], "second")
            print(field, "prior prompts", len(seen)-1, "reads", len(reads))
    elif section == 3:
        _, second, _, _ = pair()
        for name, messages in [("all", second.all_messages()), ("new", second.new_messages())]:
            print(name, "prompts", len(prompts(messages)), "first", amount(messages, "first"),
                  "second", amount(messages, "second"))
    else:
        first, second, _, reads = pair([])
        print("first lookup:", amount(first.new_messages(), "first"))
        print("second reads:", reads)
        value = amount(second.new_messages(), "second")
        print("second decision:", "unavailable" if value is None else value)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    run(parser.parse_args().section)
