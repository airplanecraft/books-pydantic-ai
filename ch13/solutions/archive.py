"""Check an archive label.
Book: Chapter 13, section 13.4
Run: python -m ch13.solutions.archive
"""
from ch13.lab import prepare, show

slip = {"case": "A12", "term": "folio", "note": "restricted shelf location"}
words = {"folio": "a numbered leaf"}
receipt = prepare(slip, words)
assert not receipt.child and receipt.output.endswith("a numbered leaf")
show(receipt)
missing = prepare(dict(slip, term="quarto"), words, delegate=False)
assert not missing.parent and "review" in missing.output
show(missing)
