"""Check parcel weight with colliding reference weights.
Book: Chapter 15, section 15.3
Run: python -m ch15.solutions.locker
"""
from ch15.check import verify

rows = {"L1": 6, "L2": 6}
verify("authorized", "L1", "L1", rows, "propose 6", ["L1"])
verify("neighbor", "L1", "L2", rows, "review", [])
rows["L2"] = 9
verify("changed weight", "L1", "L2", rows, "review", [])
verify("removed parcel", "L3", "L3", rows, "review", ["L3"])
