"""Check the offline starter or the independent archive task.
Book: Chapter 10, section 10.4
Run: python -m ch10.check --starter
"""
import argparse
from ch10.lab import amount, pair, starter


def check_archive(rule):
    saved = ("A", "box1", "scan", 1)
    for i, value in enumerate(("B", "box2", "loan", 2)):
        current = list(saved)
        current[i] = value
        assert rule(saved, tuple(current), True, ["note"]) == []
    assert rule(saved, saved, False, ["note"]) == []
    assert rule(saved, saved, True, ["note"]) == ["note"]
    print("archive: six cases passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--starter", action="store_true")
    if parser.parse_args().starter:
        scope, data = starter()
        assert data["confirmed"] is True and scope.revision == 1
        first, second, seen, reads = pair([])
        assert amount(first.new_messages(), "first") == 20 and amount(second.new_messages(), "second") is None
        assert seen == data["turns"] and reads == [(scope.account, scope.invoice)]
        print("starter: two prompts, one missing current record")
    else:
        from ch10.task import archive_history
        check_archive(archive_history)
