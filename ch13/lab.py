"""Compare two sources for a billing glossary note.
Book: Chapter 13, section 13.1
Run: python -m ch13.demo 2
"""
from dataclasses import dataclass, field

from pydantic_ai import Agent
from pydantic_ai.messages import ModelResponse, TextPart, UserPromptPart
from pydantic_ai.models.function import FunctionModel

WORDS = {"credit": "an entry reducing the amount due"}
SENSES = {"reserve": "funds held aside | a booking"}
SLIP = {"case": "B17", "term": "reserve", "note": "private customer memo"}


@dataclass
class Receipt:
    parent: list[str] = field(default_factory=list)
    child: list[str] = field(default_factory=list)
    output: str = ""


def local_agent(log, respond):
    def model(messages, info):
        prompt = next(part.content for message in messages for part in message.parts
                      if isinstance(part, UserPromptPart))
        log.append(prompt)
        return ModelResponse(parts=[TextPart(respond(prompt))])
    return Agent(FunctionModel(model))


# region: lookup
def lookup(term, words):
    return words.get(term)
# endregion


# region: narrow
def ask(term, child):
    return child.run_sync(term).output
# endregion


class SpecialistUnavailable(Exception):
    """The local specialist cannot complete this request."""


def prepare(slip, words, *, delegate=True, fail=False):
    receipt = Receipt()
    term = slip["term"]
    meaning = lookup(term, words)

    def explain(question):
        if fail:
            raise SpecialistUnavailable(question)
        return SENSES.get(question, "no documented senses")

    # region: route
    if meaning is None and delegate:
        child = local_agent(receipt.child, explain)
        try:
            meaning = ask(term, child)
        except SpecialistUnavailable:
            meaning = None
    if meaning is None:
        receipt.output = "review: glossary unavailable"
        return receipt
    # endregion

    # region: finish
    parent = local_agent(receipt.parent, lambda prompt: prompt)
    prompt = f'{slip["case"]} / {term} = {meaning}'
    receipt.output = parent.run_sync(prompt).output
    return receipt
    # endregion


def show(receipt):
    print("child input:", receipt.child)
    print("result:", receipt.output)
    print(f"requests: parent={len(receipt.parent)} child={len(receipt.child)} "
          f"total={len(receipt.parent) + len(receipt.child)}")
