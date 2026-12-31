"""Receive model requests and count local deliveries.
Book: Chapter 3, section 3.1
Run: python -m ch03.demo 1
"""
from pydantic_ai import Agent
from pydantic_ai.messages import ModelResponse, TextPart
from pydantic_ai.models.function import FunctionModel

# region: envelope
INSTRUCTION = "Identify the packet."
QUESTION = "Please check P07."
# endregion


class Desk:
    def __init__(self, instruction=INSTRUCTION):
        self.receipts = []
        self.agent = Agent(FunctionModel(self.receive), instructions=instruction)

    # region: receipt
    def receive(self, messages, info):
        request = messages[0]
        self.receipts.append((
            request.instructions,
            request.parts[0].content,
            info.model_settings["temperature"],
        ))
        return ModelResponse(parts=[TextPart("recorded")])
    # endregion

    # region: settings
    def ask(self, question, temperature):
        result = self.agent.run_sync(
            question, model_settings={"temperature": temperature}
        )
        return result.output
    # endregion

    # region: route
    def route(self, provider, value, temperature=0.0):
        if provider != "local":
            return "configuration required"
        if isinstance(value, dict):
            return value["code"]
        return self.ask(value, temperature)
    # endregion
