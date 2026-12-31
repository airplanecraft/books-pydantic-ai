"""Carry conversation context and read current evidence.
Book: Chapter 10, section 10.1
Run: python -m ch10.demo 1
"""
import json
from dataclasses import dataclass
from pathlib import Path
from pydantic_ai import Agent
from pydantic_ai.models.function import FunctionModel
from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart, UserPromptPart


@dataclass(frozen=True)
class Scope:
    account: str
    ticket: str
    invoice: str
    revision: int


def starter():
    row = json.loads(Path(__file__).with_name("starter").joinpath("desk.json").read_text())
    return Scope(**row["session"]), row


# region: select
def select(saved_scope, current_scope, confirmed, saved_messages):
    if confirmed and saved_scope == current_scope:
        return saved_messages
    return []
# endregion


def prompts(messages):
    return [part.content for message in messages for part in message.parts
            if isinstance(part, UserPromptPart)]


def turn(scope, confirmed, prompt, history, rows, call_id):
    observed, reads = [], []
    def model(messages, info):
        if not observed:
            observed.extend(prompts(messages))
            if confirmed:
                call = ToolCallPart("lookup", {"invoice": scope.invoice}, tool_call_id=call_id)
                return ModelResponse(parts=[call])
        return ModelResponse(parts=[TextPart("complete" if confirmed else "confirmation required")])

    agent = Agent(FunctionModel(model))

    @agent.tool_plain
    def lookup(invoice: str) -> dict:
        """Read the confirmed invoice in the session account."""
        if not confirmed or invoice != scope.invoice:
            return {"status": "unavailable"}
        reads.append((scope.account, invoice))
        matches = [row for row in rows if (row["account"], row["invoice"]) == reads[-1]]
        if len(matches) != 1:
            return {"status": "unavailable"}
        return {"status": "found", "cents": matches[0]["cents"]}

    # region: continue
    result = agent.run_sync(prompt, message_history=history)
    return result, observed, reads
    # endregion


# region: current
def amount(messages, call_id):
    parts = [p for m in messages for p in m.parts]
    matching = [p for p in parts if isinstance(p, (ToolCallPart, ToolReturnPart))
                and p.tool_name == "lookup" and p.tool_call_id == call_id]
    calls = [p for p in matching if isinstance(p, ToolCallPart)]
    replies = [p for p in matching if isinstance(p, ToolReturnPart)]
    if len(calls) != 1 or len(replies) != 1 or replies[0].outcome != "success":
        return None
    row = replies[0].content
    if isinstance(row, dict) and row.get("status") == "found":
        cents = row.get("cents")
        if type(cents) is int and cents >= 0:
            return cents
    return None
# endregion


def pair(second_rows=None):
    scope, data = starter()
    confirmed = data["confirmed"]
    first, _, _ = turn(scope, confirmed, data["turns"][0], [], data["invoices"], "first")
    history = select(scope, scope, confirmed, first.all_messages())
    second, seen, reads = turn(scope, confirmed, data["turns"][1], history,
                               data["invoices"] if second_rows is None else second_rows, "second")
    return first, second, seen, reads
