"""Compare a draft against the original dispatch reference.
Book: Chapter 4, section 4.4
Run: python -m ch04.solutions.dispatch
"""
def decision(ticket, draft):
    return "match" if draft.parcel == ticket["parcel"] else "hold"
