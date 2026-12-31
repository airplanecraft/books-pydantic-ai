"""Observe real tool dispatch using scripted model responses.
Book: Chapter 7, section 7.1
Run: python -m ch07.demo 1
"""
import json
from dataclasses import dataclass, field
from pathlib import Path

from pydantic_ai import Agent, RunContext
from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import FunctionModel


def records():
    return json.loads(Path(__file__).with_name("records.json").read_text())


@dataclass
class Desk:
    account: str
    selected: str
    balances: dict
    reads: list = field(default_factory=list)
    entries: int = 0

    def read(self, key):
        self.reads.append(key)
        return self.balances.get(key)


def desk(selected=None):
    rows = records()
    balances = {(r["account"], r["invoice"]): r["available_cents"] for r in rows["records"]}
    return Desk(rows["session"]["account"], selected or rows["confirmation"]["invoice"], balances)


def agent_for(model):
    agent = Agent(model, deps_type=Desk)
    # region: term
    @agent.tool_plain
    def term(word: str) -> str:
        """Read a billing term from the public glossary."""
        return {"posted": "entered in the ledger"}.get(word, "unknown term")
    # endregion

    # region: lookup
    @agent.tool
    def lookup(ctx: RunContext[Desk], invoice: str) -> dict:
        """Read a selected invoice for the current account."""
        store = ctx.deps
        store.entries += 1
        if invoice != store.selected:
            return {"status": "unavailable"}
        cents = store.read((store.account, invoice))
        if cents is None:
            return {"status": "unavailable"}
        return {"status": "found", "available_cents": cents}
    # endregion
    return agent


def run(store, name, args):
    schemas = {}
    def respond(messages, info):
        if not schemas:
            schemas.update({t.name: t.parameters_json_schema for t in info.function_tools})
            return ModelResponse(parts=[ToolCallPart(name, args, tool_call_id="c7")])
        return ModelResponse(parts=[TextPart("finished")])

    result = agent_for(FunctionModel(respond)).run_sync("Read the selected record.", deps=store)
    return result, schemas


# region: pair
def balance(messages, name, call_id):
    parts = [part for message in messages for part in message.parts]
    def matches(part):
        return part.tool_name == name and part.tool_call_id == call_id
    calls = [p for p in parts if isinstance(p, ToolCallPart) and matches(p)]
    returns = [p for p in parts if isinstance(p, ToolReturnPart) and matches(p)]
    if len(calls) != 1 or len(returns) != 1:
        return None
    reply = returns[0]
    row = reply.content
    if reply.outcome != "success" or not isinstance(row, dict):
        return None
    if row.get("status") != "found":
        return None
    cents = row.get("available_cents")
    return cents if type(cents) is int and cents >= 0 else None
# endregion
