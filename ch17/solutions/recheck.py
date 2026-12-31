"""Change available capacity after an interrupted reservation.
Book: Chapter 17, section 17.4
Run: python -m ch17.solutions.recheck
"""
from ch17.store import deliver, open_store

db = open_store(":memory:")
for slow, capacity in ((True, 4000), (False, 2000), (False, 4000), (False, 0)):
    status, keys, decision = deliver(db, "reserve-8", timeout=slow, balance=capacity)
    reports, = db.execute("SELECT count(*) FROM reports").fetchone()
    print(status, keys, decision, reports)
db.close()
