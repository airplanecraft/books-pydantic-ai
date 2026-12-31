"""Compare the checked result with the source ticket.
Book: Chapter 4, section 4.2
Run: python -m ch04.demo 2
"""
import argparse

from pydantic import ValidationError
from pydantic_ai import Agent
from pydantic_ai.exceptions import ModelFeatureUnsupportedError

from ch04.lab import Draft, extract, scripted, select, ticket


def run(section):
    source = ticket()
    fields = {"code": "P07", "seats": 2}
    seen = []
    model = scripted(fields, seen)
    if section == 1:
        print("message:", source["message"])
        draft = extract(model, source["message"])
        print(type(draft).__name__, draft.code, draft.seats)
    elif section == 2:
        extract(model, source["message"])
        tool = seen[0].output_tools[0]
        print("output tool:", tool.name)
        print("required:", ", ".join(tool.parameters_json_schema["required"]))
        for name, spec in tool.parameters_json_schema["properties"].items():
            print(name, spec["type"])
        for row in ({"code": "P07"}, {**fields, "seats": "2"}, fields):
            try:
                draft = Draft.model_validate(row)
            except ValidationError as exc:
                error = exc.errors()[0]
                print(error["loc"][0], error["type"])
            else:
                print("accepted:", draft.code, draft.seats)
    elif section == 3:
        for mode, native in (("native", False), ("tool", False),
                             ("native", True), ("prompted", False)):
            seen = []
            model = scripted(fields, seen, native)
            agent = Agent(model, output_type=select(mode))
            try:
                draft = agent.run_sync(source["message"]).output
            except ModelFeatureUnsupportedError:
                status = "unsupported"
            else:
                status = draft.code
            print(f"{mode} native-support={native} calls={len(seen)} {status}")
    else:
        for reference in ("P07", "P7"):
            draft = extract(scripted({**fields, "code": reference}, []), source["message"])
            print(f"source={source['code']} draft={draft.code} seats={draft.seats}",
                  "match" if draft.code == source["code"] else "hold")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    run(parser.parse_args().section)
