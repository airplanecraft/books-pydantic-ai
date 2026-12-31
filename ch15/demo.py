"""Print the model path, application decision and repository reads.
Book: Chapter 15, section 15.1
Run: python -m ch15.demo 1
"""
import argparse

from ch15.lab import Repository, run_case


def show(request, proposed, *, skip_tool=False):
    repository = Repository({"B41": 40, "B42": 20})
    receipt = run_case(request, proposed, repository, skip_tool=skip_tool)
    print(f"request={request} proposed={proposed}")
    print("model:", receipt.turns, "reads:", repository.reads)
    print("evidence:", receipt.evidence, "decision:", receipt.decision)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    section = parser.parse_args().section
    if section == 1:
        show("B41", "B41")
    elif section == 2:
        show("B43", "B43")
    elif section == 3:
        show("B41", "B42")
    else:
        show("B41", "B41", skip_tool=True)
