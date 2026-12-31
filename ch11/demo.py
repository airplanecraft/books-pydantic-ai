"""Inspect the definitions delivered to a local scripted model.
Book: Chapter 11, section 11.4
Run: python -m ch11.demo 4
"""
import argparse
from pydantic_ai import Agent, UserError
from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import FunctionModel
from ch11.desk import Desk, billing, catalog, read_receipt, words


def visit(desk, sets, name=None, args=None, revoke=False):
    seen = []
    returned = []

    def respond(messages, info):
        names = sorted(tool.name for tool in info.function_tools)
        seen.append(names)
        if len(seen) == 1 and name in names:
            if revoke:
                desk.data["roles"][desk.person] = "guide"
            return ModelResponse(parts=[ToolCallPart(name, args, tool_call_id="ticket-1")])
        for part in messages[-1].parts:
            if isinstance(part, ToolReturnPart):
                returned.append(part.content)
        return ModelResponse(parts=[TextPart("finished")])

    Agent(FunctionModel(respond), deps_type=Desk, toolsets=sets).run_sync("Inspect desk", deps=desk)
    return seen, returned


def run(section):
    desk = Desk.open()
    if section == 1:
        for label, group, args in (("dictionary", words, {"term": "posted"}),
                                   ("receipts", billing, {"invoice": "I7"})):
            seen, returned = visit(desk, [group], "lookup", args)
            print(label, seen[0], returned[0])
    elif section == 2:
        try:
            visit(desk, [words, billing])
        except UserError as error:
            print("collision:", str(error).splitlines()[0])
        print("combined:", visit(desk, catalog())[0][0])
    elif section == 3:
        for task, person in (("guide", "Ada"), ("billing", "Bo"), ("billing", "Ada")):
            desk = Desk.open(task=task, person=person)
            seen, returned = visit(desk, catalog(), "billing_lookup", {"invoice": "I7"})
            print(task, person, seen[0], returned, desk.reads)
    else:
        seen, returned = visit(desk, catalog(), "billing_lookup", {"invoice": "I7"}, revoke=True)
        print("before:", seen[0])
        print("requested billing_lookup:", returned[0], "reads:", len(desk.reads))
        print("after:", seen[-1])
        print("manual:", read_receipt(desk, "I7"), "reads:", len(desk.reads))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    run(parser.parse_args().section)
