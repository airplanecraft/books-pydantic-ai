"""Count requests, ledger reads and accepted proposals separately.
Book: Chapter 17, section 17.2
Run: python -m ch17.demo 2
"""
from dataclasses import dataclass, field

from pydantic import BaseModel
from pydantic_ai import Agent, ModelRetry
from pydantic_ai.exceptions import UsageLimitExceeded
from pydantic_ai.messages import ModelResponse, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import FunctionModel
from pydantic_ai.usage import RunUsage, UsageLimits


class Amount(BaseModel):
    cents: int


@dataclass
class Attempt:
    calls: int = 0
    reads: list[str] = field(default_factory=list)
    proposals: list[int] = field(default_factory=list)
    reports: list[str] = field(default_factory=list)
    status: str = "incomplete"
    requests: int = 0


def run_case(cap, *, wrong=False, timeout=False, balance=4000):
    attempt = Attempt()
    usage = RunUsage()
    observed = {}

    def respond(messages, info):
        attempt.calls += 1
        if not attempt.reads:
            return ModelResponse(parts=[ToolCallPart("available", {})])
        if timeout:
            raise TimeoutError("Local provider double timed out")
        correcting = any(isinstance(part, ToolReturnPart) and part.outcome == "retried"
                         for part in messages[-1].parts)
        cents = 2000 if wrong and not correcting else 4000
        attempt.proposals.append(cents)
        return ModelResponse(parts=[ToolCallPart(info.output_tools[0].name, {"cents": cents})])

    agent = Agent(FunctionModel(respond), output_type=Amount, retries=1)

    @agent.tool_plain
    def available() -> int:
        attempt.reads.append("P07")
        observed["P07"] = balance
        return balance

    # region: bind
    @agent.output_validator
    def bind(value: Amount) -> Amount:
        if value.cents != 4000:
            raise ModelRetry("Use the amount the customer confirmed.")
        return value
    # endregion

    # region: limit
    try:
        result = agent.run_sync("Confirmed 4000 cents for P07", usage=usage,
                                usage_limits=UsageLimits(request_limit=cap))
    except UsageLimitExceeded:
        attempt.status = "budget"
    except TimeoutError:
        attempt.status = "timeout"
    else:
        if result.output.cents <= observed["P07"]:
            attempt.reports.append("eligible_for_review")
            attempt.status = "ready"
        else:
            attempt.status = "business_stop"
    # endregion
    attempt.requests = usage.requests
    return attempt
