"""Look up an invoice using an application-supplied account.
Book: Chapter 6, section 6.2
Run: python -m ch06.demo 2
"""
from dataclasses import dataclass
from types import MappingProxyType

from pydantic_ai import Agent, RunContext
from pydantic_ai.models.test import TestModel


# region: repository
class Repository:
    def __init__(self, rows):
        self._rows = MappingProxyType(dict(rows))
        self.reads = []

    def lookup(self, account: str, invoice: str) -> int | None:
        key = (account, invoice)
        self.reads.append(key)
        return self._rows.get(key)
# endregion


# region: dependencies
@dataclass(frozen=True)
class Desk:
    account: str
    invoice: str
    repository: Repository
# endregion


def sample():
    return Repository({("blue", "I7"): 4000, ("red", "I7"): 900,
                       ("red", "I9"): 0})


# region: callback
agent = Agent(TestModel(custom_output_text="ready"), deps_type=Desk)


@agent.instructions
def inspect_selection(ctx: RunContext[Desk]) -> str:
    desk = ctx.deps
    cents = desk.repository.lookup(desk.account, desk.invoice)
    if cents is None:
        return "Selected balance unavailable."
    return f"Selected balance in cents: {cents}."
# endregion


# region: run
def observe(prompt: str, desk: Desk):
    result = agent.run_sync(prompt, deps=desk)
    return result.new_messages()[0].instructions, result.output
# endregion
