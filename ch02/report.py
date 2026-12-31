"""Report the field and reason for each rejected value.
Book: Chapter 2, section 2.4
Run: python -m ch02.demo 4
"""
# region: inspect
from pydantic import BaseModel, ValidationError


def inspect_record(model: type[BaseModel], row: dict) -> str:
    try:
        record = model.model_validate(row)
    except ValidationError as failure:
        problems = []
        for error in failure.errors():
            path = ".".join(str(part) for part in error["loc"])
            problems.append(f"{path}={error['type']}")
        return "reject " + ", ".join(problems)
    return f"accept quantity={record.quantity}"
# endregion
