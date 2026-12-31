"""Check the decision and the observed reads for each input.
Book: Chapter 15, section 15.3
Run: python -m ch15.check
"""
import argparse

from ch15.lab import Repository, run_case


# region: assertions
def verify(label, request, proposed, rows, expected, reads, *, skip_tool=False):
    repository = Repository(rows)
    receipt = run_case(request, proposed, repository, skip_tool=skip_tool)
    observed = (receipt.decision, repository.reads)
    print(label, observed)
    assert observed == (expected, reads), f"{label}: expected {(expected, reads)}"
# endregion


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    args = parser.parse_args()
    rows = {"B41": 40, "B42": 20}
    verify("control", "B41", "B41", rows, "propose 40", ["B41"])
    if args.starter:
        return
    verify("substitution", "B41", "B42", rows, "review", [])
    verify("absent", "B43", "B43", rows, "review", ["B43"])
    verify("no call", "B41", "B41", rows, "review", [], skip_tool=True)
    verify("zero", "B44", "B44", {"B44": 0}, "propose 0", ["B44"])


if __name__ == "__main__":
    main()
