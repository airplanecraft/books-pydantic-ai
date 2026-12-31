"""Inspect a local tool run.
Book: Chapter 7, section 7.1
Run: python -m ch07.demo 1
"""
import argparse
from pydantic_ai.messages import ModelRequest, ToolReturnPart
from ch07.lab import balance, desk, run


def demonstrate(number):
    if number == 1:
        for name, args in [("term", {"word": "posted"}), ("lookup", {"invoice": "I7"})]:
            store = desk()
            result, _ = run(store, name, args)
            reply = next(p for m in result.new_messages() for p in m.parts if isinstance(p, ToolReturnPart))
            print(name, reply.content, "reads", store.reads)
    elif number == 2:
        store = desk()
        result, schemas = run(store, "lookup", {"invoice": ["I7"]})
        print("lookup properties", sorted(schemas["lookup"]["properties"]))
        print("required", schemas["lookup"]["required"])
        retry = next(p for m in result.new_messages() for p in m.parts if isinstance(p, ToolReturnPart) and p.outcome == "retried")
        print("validation", retry.content[0]["type"], "entries", store.entries, "reads", store.reads)
    elif number == 3:
        for label, selected, invoice in [("argument mismatch","I7","I9"),("selected but missing","I9","I9"),("found","I7","I7")]:
            store = desk(selected)
            result, _ = run(store, "lookup", {"invoice": invoice})
            print(label, "reads", store.reads, "balance", balance(result.new_messages(), "lookup", "c7"))
    else:
        result, _ = run(desk(), "lookup", {"invoice": "I7"})
        messages = result.new_messages()
        for message in messages:
            for part in message.parts:
                print(part.part_kind, getattr(part, "tool_name", "-"), getattr(part, "tool_call_id", "-"))
        for label, extras in variants():
            print(label, balance(messages + extras, "lookup", "c7"))


def variants():
    def extra(name, call_id):
        return ModelRequest(parts=[ToolReturnPart(name, {"status":"found","available_cents":999}, tool_call_id=call_id)])
    return [("other ID", [extra("lookup","c8")]), ("other name", [extra("final_result","c7")]),
            ("duplicate", [extra("lookup","c7")])]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1,5))
    demonstrate(parser.parse_args().section)
