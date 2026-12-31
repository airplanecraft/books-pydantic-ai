"""Compare local model proposals with a confirmed request.
Book: Chapter 8, section 8.2
Run: python -m ch08.demo 2
"""
from dataclasses import dataclass

from pydantic import BaseModel, ConfigDict, Field
from pydantic_ai import Agent, ModelRetry, RunContext, UnexpectedModelBehavior
from pydantic_ai.messages import ModelResponse, ToolReturnPart, ToolCallPart
from pydantic_ai.models.function import FunctionModel


@dataclass(frozen=True)
class Confirmation:
    account: str = "blue"
    invoice: str = "I7"
    cents: int = 4000


class Proposal(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    invoice: str
    cents: int = Field(gt=0)


def bind(agent):
    # region: bind
    @agent.output_validator
    def compare(ctx: RunContext[Confirmation], proposal: Proposal) -> Proposal:
        if proposal.invoice != ctx.deps.invoice:
            raise ModelRetry("Copy the confirmed invoice.")
        if proposal.cents != ctx.deps.cents:
            raise ModelRetry("Copy the confirmed amount in cents.")
        return proposal
    # endregion


def run(rows, *, bound=True, retries=1, confirmed=Confirmation()):
    attempts = []
    def respond(messages, info):
        for part in messages[-1].parts:
            if isinstance(part, ToolReturnPart) and part.outcome == "retried":
                print(f"feedback: {part.content}")
        invoice, cents = rows[len(attempts)]
        attempts.append((invoice, cents))
        print(f"proposal {len(attempts)}: {invoice} {cents}")
        name = info.output_tools[0].name
        return ModelResponse(parts=[ToolCallPart(name, dict(invoice=invoice, cents=cents))])

    model = FunctionModel(respond)
    # region: agent
    agent = Agent(model, deps_type=Confirmation, output_type=Proposal,
                  retries={"output": retries})
    if bound:
        bind(agent)
    # endregion
    prompt = f"Prepare the confirmed request for {confirmed.invoice}, {confirmed.cents} cents."
    # region: catch
    try:
        result = agent.run_sync(prompt, deps=confirmed)
    except UnexpectedModelBehavior as error:
        print(f"stopped: {type(error).__name__}")
        return None
    return result.output
    # endregion


def display(result):
    if result is None:
        print("no proposal released")
    else:
        print(f"released: {result.invoice} {result.cents}")
