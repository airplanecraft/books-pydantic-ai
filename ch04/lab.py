"""Run a scripted response through a real agent.
Book: Chapter 4, section 4.1
Run: python -m ch04.demo 1
"""
import json
from pathlib import Path

from pydantic import BaseModel, ConfigDict
from pydantic_ai import Agent, NativeOutput, PromptedOutput, ToolOutput
from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart
from pydantic_ai.models.function import FunctionModel


# region: draft
class Draft(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    code: str
    seats: int
# endregion


def ticket():
    path = Path(__file__).parent / "starter/ticket.json"
    return json.loads(path.read_text(encoding="utf-8"))


def scripted(fields, seen, native=False):
    def respond(messages, info):
        seen.append(info)
        if info.output_tools:
            # region: reply
            tool = info.output_tools[0]
            part = ToolCallPart(tool.name, fields)
            # endregion
        else:
            part = TextPart(json.dumps(fields))
        return ModelResponse(parts=[part])

    return FunctionModel(respond, profile={
        "supports_json_schema_output": native,
        "supports_tools": True,
    })


def extract(model, message):
    # region: extract
    agent = Agent(model, output_type=Draft)
    result = agent.run_sync(message)
    return result.output
    # endregion


def select(mode):
    # region: modes
    choices = {
        "tool": ToolOutput(Draft),
        "native": NativeOutput(Draft),
        "prompted": PromptedOutput(Draft),
    }
    return choices[mode]
    # endregion
