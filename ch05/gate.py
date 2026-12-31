"""Route a checked draft and bind choices to the offer shown.
Book: Chapter 5, section 5.2
Run: python -m ch05.demo 2
"""
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Draft(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)
    ticket: str
    intent: Literal["question", "change"]
    current: int = Field(ge=0)
    number: int | None = Field(ge=0)
    quoted_cents: int | None = Field(ge=0)


def starter() -> Draft:
    return Draft.model_validate_json((Path(__file__).parent / "starter/draft.json").read_text())


# region: route
def route(draft: Draft) -> str:
    if draft.intent == "question":
        return "information"
    return "clarify"
# endregion


# region: candidates
def candidates(draft: Draft) -> dict[str, int]:
    if draft.number is None:
        return {}
    targets = {"to": draft.number}
    if draft.number <= draft.current:
        targets["by"] = draft.current - draft.number
    return targets
# endregion


@dataclass(frozen=True)
class Choice:
    event_id: str
    offer_id: str
    option: str


@dataclass(frozen=True)
class Snapshot:
    ticket: str
    offer_id: str
    event_id: str
    target: int
    cents: int


# region: capture
def capture(draft: Draft, offer_id: str,
            event: Choice | None) -> Snapshot | None:
    if route(draft) != "clarify" or event is None:
        return None
    if event.offer_id != offer_id or draft.quoted_cents is None:
        return None
    target = candidates(draft).get(event.option)
    if target is None:
        return None
    return Snapshot(draft.ticket, offer_id, event.event_id,
                    target, draft.quoted_cents)
# endregion


class Desk:
    def __init__(self):
        self.model_calls = 0
        self.invoice_reads = 0

    def scripted_draft(self):
        self.model_calls += 1
        return starter()

    def submit_form(self, draft: Draft, event_id: str, target: int) -> Snapshot | None:
        return from_form(draft, event_id, target)

    def process_choice(self, draft: Draft, event: Choice) -> Snapshot | None:
        return capture(draft, "offer-1", event)

    def read_invoice(self):
        self.invoice_reads += 1
        return "synthetic invoice"


def from_form(draft: Draft, event_id: str, target: int) -> Snapshot | None:
    if type(target) is not int or target < 0:
        return None
    form = Draft.model_validate({**draft.model_dump(), "number": target})
    return capture(form, "form-1", Choice(event_id, "form-1", "to"))
