"""Store one local report per confirmed request across sequential deliveries.
Book: Chapter 17, section 17.4
Run: python -m ch17.demo 4
"""
import sqlite3

from ch17.lab import run_case


def open_store(path):
    db = sqlite3.connect(path)
    db.execute("CREATE TABLE IF NOT EXISTS requests (id TEXT PRIMARY KEY, status TEXT)")
    db.execute("CREATE TABLE IF NOT EXISTS reports (id TEXT PRIMARY KEY, decision TEXT)")
    return db


def deliver(db, request_id, *, timeout=False, balance=4000):
    # Every request in this fixture carries the same immutable P07 confirmation.
    # region: saved
    saved = db.execute("SELECT decision FROM reports WHERE id=?",
        (request_id,)).fetchone()
    if saved:
        return "already_complete", [], saved[0]
    with db:
        db.execute("INSERT OR IGNORE INTO requests VALUES (?, 'incomplete')",
            (request_id,))
    # endregion
    attempt = run_case(2, timeout=timeout, balance=balance)
    if attempt.reports:
        # region: commit
        with db:
            db.execute("INSERT OR IGNORE INTO reports VALUES (?, ?)",
                       (request_id, attempt.reports[0]))
            db.execute("UPDATE requests SET status='complete' WHERE id=?",
                (request_id,))
        # endregion
    return attempt.status, attempt.reads, attempt.reports[0] if attempt.reports else "-"
