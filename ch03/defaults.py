"""Compare agent and per-run settings at the same local receiver.
Book: Chapter 3, section 3.2
Run: python -m ch03.defaults
"""
from pydantic_ai import Agent
from pydantic_ai.models.function import FunctionModel

from ch03.lab import Desk, INSTRUCTION, QUESTION


# region: defaults
def experiment():
    desk = Desk()
    agent = Agent(
        FunctionModel(desk.receive),
        instructions=INSTRUCTION,
        model_settings={"temperature": 0.2},
    )
    agent.run_sync(QUESTION)
    agent.run_sync(QUESTION, model_settings={"temperature": 0.0})
    agent.run_sync(QUESTION)
    return desk.receipts
# endregion


if __name__ == "__main__":
    for number, (job, question, setting) in enumerate(experiment(), 1):
        print(number, job, question, setting)
