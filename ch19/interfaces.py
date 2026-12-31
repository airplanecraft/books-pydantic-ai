"""Supply the scoped read interface, clock and local agent.
Book: Chapter 19, section 19.2
Run: python -m ch19.demo 1
"""
import json
from dataclasses import dataclass, field
from pathlib import Path

from pydantic_ai import Agent
from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import FunctionModel
from pydantic_ai.usage import UsageLimits


def fixture(name):
    return json.loads((Path(__file__).parent / "starter" / name).read_text())


# region: intent
@dataclass(frozen=True)
class Intent:
    action: str
    resource: str
    quantity: int
    version: int = 1
# endregion


@dataclass
class Desk:
    account: str = "A"
    permitted: bool = True
    day: int = 12
    reads: int = 0
    requests: int = 0
    prompt: str = "Check the selected record."
    stages: list[str] = field(default_factory=list)


# region: scoped
def lookup(desk, rows, resource, column):
    if not desk.permitted:
        return None
    desk.reads += 1
    desk.stages.append("scoped_lookup")
    return next((row for row in rows if row["account"] == desk.account
                 and row[column] == resource), None)
# endregion


def consult(desk, rows, resource, column):
    """Bind all query parameters on the application side."""
    if not desk.permitted:
        raise ValueError("permission required")
    seen = []

    def model(messages, info):
        if not isinstance(messages[-1].parts[0], ToolReturnPart):
            return ModelResponse(parts=[ToolCallPart("read_record", {})])
        return ModelResponse(parts=[TextPart("lookup complete")])

    agent = Agent(FunctionModel(model))

    @agent.tool_plain
    def read_record() -> str:
        """Check the bound resource within the active account."""
        seen.append(lookup(desk, rows, resource, column))
        return "found" if seen[-1] else "unavailable"

    result = agent.run_sync(desk.prompt, usage_limits=UsageLimits(request_limit=2))
    desk.requests += result.usage.requests
    return seen[0]
