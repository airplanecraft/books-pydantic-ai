"""Check an account transfer when both accounts use the same receipt number.
Book: Chapter 11, section 11.4
Run: python -m ch11.solutions.transfer
"""
from ch11.desk import Desk, read_receipt


def resume(desk, confirmed_account, invoice):
    if confirmed_account != desk.account:
        return "unavailable"
    return read_receipt(desk, invoice)


if __name__ == "__main__":
    desk = Desk.open()
    desk.data["records"]["gold"] = {"I7": "gold receipt"}
    desk.account = "gold"
    for confirmed in ("blue", "gold"):
        result = resume(desk, confirmed, "I7")
        print(confirmed, result, desk.reads)
        if confirmed == "blue":
            assert result == "unavailable" and desk.reads == []
        else:
            assert result == "gold receipt" and desk.reads == [("gold", "I7")]
