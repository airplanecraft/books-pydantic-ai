"""Prove the tool route stops when tool support is unavailable.
Book: Chapter 4, section 4.3
Run: python -m ch04.solutions.profile
"""
from pydantic_ai import Agent
from pydantic_ai.exceptions import ModelFeatureUnsupportedError
from pydantic_ai.messages import ModelResponse, TextPart
from pydantic_ai.models.function import FunctionModel

from ch04.lab import select, ticket


def main():
    calls = []

    def respond(messages, info):
        calls.append(info)
        return ModelResponse(parts=[TextPart('{"code":"P07","seats":2}')])

    model = FunctionModel(respond, profile={"supports_tools": False})
    for mode in ("tool", "prompted"):
        before = len(calls)
        try:
            result = Agent(model, output_type=select(mode)).run_sync(ticket()["message"])
        except ModelFeatureUnsupportedError:
            assert mode == "tool" and len(calls) == before
            print(mode, "stopped", len(calls) - before)
        else:
            assert mode == "prompted" and result.output.seats == 2 and len(calls) == before + 1
            print(mode, result.output.code, len(calls) - before)


if __name__ == "__main__":
    main()
