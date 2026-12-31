"""Build a task-specific catalog and guard the data read.
Book: Chapter 11, section 11.3
Run: python -m ch11.demo 3
"""
import json
from dataclasses import dataclass, field
from pathlib import Path
from pydantic_ai import FunctionToolset, RunContext


@dataclass
class Desk:
    data: dict
    person: str = "Ada"
    account: str = "blue"
    selected: str = "I7"
    task: str = "billing"
    reads: list = field(default_factory=list)

    @classmethod
    def open(cls, **settings):
        data = json.loads((Path(__file__).parent / "starter/desk.json").read_text())
        return cls(data, **settings)

    def permitted(self):
        return self.task == "billing" and self.data["roles"].get(self.person) == "billing"

    def fetch(self, invoice):
        self.reads.append((self.account, invoice))
        return self.data["records"].get(self.account, {}).get(invoice, "unavailable")


# region: guard
def read_receipt(desk: Desk, invoice: str) -> str:
    if not desk.permitted() or invoice != desk.selected:
        return "unavailable"
    return desk.fetch(invoice)
# endregion


# region: groups
words = FunctionToolset()
billing = FunctionToolset()


@words.tool(name="lookup")
def define(ctx: RunContext[Desk], term: str) -> str:
    """Explain a word from the desk dictionary."""
    return ctx.deps.data["terms"].get(term, "unknown term")


@billing.tool(name="lookup")
def receipt(ctx: RunContext[Desk], invoice: str) -> str:
    """Read the selected receipt."""
    return read_receipt(ctx.deps, invoice)
# endregion


# region: filter
def show_receipt(ctx, definition):
    return ctx.deps.permitted()


def catalog():
    receipts = billing.prefixed("billing").filtered(show_receipt)
    return [words.prefixed("terms"), receipts]
# endregion
