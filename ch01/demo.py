"""Send a packet code and inspect the messages for this run.
Book: Chapter 1, section 1.3
Run: python -m ch01.demo 3
"""
import argparse
import json
from pathlib import Path

from pydantic_ai import Agent
from pydantic_ai.messages import ModelRequest, UserPromptPart
from pydantic_ai.models.test import TestModel

HERE = Path(__file__).resolve().parent
WORK = Path("work/ch01")


# region: send
def send(code: str) -> dict[str, str]:
    model = TestModel(custom_output_text="ready")
    agent = Agent(model)
    result = agent.run_sync(code)
    # endregion
    # region: inspect
    for message in result.new_messages():
        if isinstance(message, ModelRequest):
            for part in message.parts:
                if isinstance(part, UserPromptPart):
                    return {"user": part.content, "reply": result.output}
    raise ValueError("No user content in the run.")
    # endregion


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=[1, 2, 3, 4])
    section = parser.parse_args().section
    codes = ["P07"]
    if section == 3:
        try:
            codes = [json.loads((HERE / "input.json").read_text())["code"]]
        except (ValueError, KeyError, OSError, TypeError):
            raise SystemExit("Restore ch01/input.json from ch01/starter/input.json.")
        if not isinstance(codes[0], str) or not codes[0]:
            raise SystemExit("Use a nonempty string for code.")
    elif section == 4:
        codes = ["P8", "P07"]
    records = []
    for code in codes:
        row = send(code)
        records.append(row)
        if section != 2:
            print(f"user={row['user']}")
        print(f"reply={row['reply']}")
    if section == 4:
        WORK.mkdir(parents=True, exist_ok=True)
        (WORK / "records.json").write_text(json.dumps(records, indent=2) + "\n")
        print("saved work/ch01/records.json")


if __name__ == "__main__":
    main()
