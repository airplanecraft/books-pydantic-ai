"""Consume a deterministic local help reply.
Book: Chapter 12, section 12.2
Run: python -m ch12.demo 2
"""
from contextlib import aclosing
from dataclasses import dataclass, field

from pydantic_ai import Agent
from pydantic_ai.models.function import FunctionModel
from pydantic_ai.models.test import TestModel


class ReplyInterrupted(Exception):
    """An interruption deliberately injected by the example source."""


@dataclass
class Attempt:
    drafts: list[str] = field(default_factory=list)
    completed: list[str] = field(default_factory=list)
    closed: bool = False
    interrupted: bool = False


# region: await
async def whole_reply():
    model = TestModel(custom_output_text="Open the receipt.")
    agent = Agent(model)
    result = await agent.run("How do I find the total?")
    return result.output
# endregion


def help_agent(attempt, pieces, stop_after):
    # region: source
    async def source(messages, info):
        try:
            for index, piece in enumerate(pieces, start=1):
                yield piece
                if index == stop_after:
                    raise ReplyInterrupted("local source stopped")
        finally:
            attempt.closed = True
    # endregion
    return Agent(FunctionModel(stream_function=source))


# region: consume
async def read_help(pieces, *, stop_after=None, delta=True):
    attempt = Attempt()
    agent = help_agent(attempt, pieces, stop_after)
    draft = ""
    try:
        async with agent.run_stream("Show help") as reply:
            texts = reply.stream_text(delta=delta, debounce_by=None)
            async with aclosing(texts):
                async for text in texts:
                    draft = draft + text if delta else text
                    attempt.drafts.append(draft)
            final = await reply.get_output()
    except ReplyInterrupted:
        attempt.interrupted = True
    else:
        attempt.completed.append(final)
    return attempt
# endregion
