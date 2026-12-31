"""Compare guest-pass limits under two current contracts.
Book: Chapter 19, section 19.4
Run: python -m ch19.solutions.studio
"""
from ch19.interfaces import fixture, Intent, Desk
from ch19.solutions.billing import decide

if __name__ == "__main__":
    request = Intent("seats", "S1", 8)
    for maximum, version in ((8,6),(7,7)):
        contract = dict(fixture("contract.json"),maximum=maximum,version=version)
        desk = Desk()
        status, reason, evidence = decide(desk, [], contract, request, request)
        print(maximum, status, reason, evidence, desk.reads)
