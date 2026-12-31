"""Drive one billing lookup through a scripted agent.
Book: Chapter 15, section 15.1
Run: python -m ch15.demo 1
"""
from dataclasses import dataclass, field

from pydantic_ai import Agent
from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import FunctionModel


# region: repository
@dataclass
class Repository:
    rows: dict[str, int]
    reads: list[str] = field(default_factory=list)

    def lookup(self, key: str) -> int | None:
        self.reads.append(key)
        return self.rows.get(key)
# endregion


@dataclass
class Receipt:
    turns: list[str] = field(default_factory=list)
    evidence: list[int | None] = field(default_factory=list)
    decision: str = "review"


def run_case(request, proposed, repository, *, skip_tool=False):
    receipt = Receipt()

    # region: script
    def respond(messages, info):
        returned = [p for p in messages[-1].parts
                    if isinstance(p, ToolReturnPart)]
        if returned or skip_tool:
            receipt.turns.append("answer")
            return ModelResponse(parts=[TextPart("ready")])
        receipt.turns.append("call")
        call = ToolCallPart("amount", {"key": proposed}, tool_call_id="read-1")
        return ModelResponse(parts=[call])
    # endregion

    agent = Agent(FunctionModel(respond))

    @agent.tool_plain
    def amount(key: str) -> int | None:
        """Read the amount for the requested billing key."""
        # region: binding
        if key != request:
            return None
        value = repository.lookup(key)
        receipt.evidence.append(value)
        return value
        # endregion

    agent.run_sync(request)
    # region: decision
    if len(receipt.evidence) == 1 and receipt.evidence[0] is not None:
        receipt.decision = f"propose {receipt.evidence[0]}"
    return receipt
    # endregion
