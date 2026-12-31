"""Supply fixed records and a warehouse-scoped read port.
Book: Chapter 20, section 20.2
Run: python -m ch20.demo 1
"""
import json
from copy import deepcopy
from pathlib import Path


def fixture(name):
    return json.loads((Path(__file__).parent / "starter" / name).read_text())


class Calendar:
    def __init__(self, scope, edition):
        self._rows = fixture("calendars.json")[edition]
        self._scope = scope
        self.edition = edition
        self.access = []

    # region: read
    def read(self, warehouse):
        self.access.append([warehouse, self.edition])
        if warehouse != self._scope:
            return None
        return deepcopy(self._rows.get(warehouse))
    # endregion
