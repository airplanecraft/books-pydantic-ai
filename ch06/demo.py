"""Run one numbered offline account experiment.
Book: Chapter 6, section 6.1
Run: python -m ch06.demo 1
"""
import argparse
from .desk import Desk, observe, sample


def run(section):
    repo = sample()
    prompt = "Use the red account."
    if section == 1:
        desk = Desk("blue", "I7", repo)
        instructions, _ = observe(prompt, desk)
        print(f"customer={prompt}\nsession={desk.account} selected={desk.invoice}")
        print(instructions)
        print(f"reads={repo.reads}")
    elif section == 2:
        for account, invoice in (("blue", "I7"), ("red", "I7"),
                                 ("blue", "I9"), ("red", "I9")):
            print(account, invoice, repo.lookup(account, invoice))
    elif section == 3:
        print("before", repo.reads)
        instructions, reply = observe(prompt, Desk("blue", "I7", repo))
        print("instructions", instructions)
        print("reply", reply)
        print("after", repo.reads)
    else:
        for account in ("blue", "red", "blue"):
            instructions, reply = observe(prompt, Desk(account, "I7", repo))
            print(account, instructions, reply)
        print("reads", repo.reads)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("section", type=int, choices=range(1, 5))
    run(parser.parse_args().section)
