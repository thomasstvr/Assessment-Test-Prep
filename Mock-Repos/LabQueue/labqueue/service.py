"""Business rules for the registration desk."""


class RequestError(Exception):
    def __init__(self, status, reason):
        super().__init__(reason)
        self.status = status
        self.reason = reason


def identity(raw):
    if not isinstance(raw, str) or not raw.strip():
        raise RequestError(400, "invalid_attendee")
    return raw.strip()


def count_confirmed(rows):
    return sum(row["state"] == "confirmed" for row in rows)


class Desk:
    def __init__(self, store):
        self.store = store

    def capacity(self, code):
        seats = self.store.capacity(code)
        if seats is None:
            raise RequestError(404, "unknown_workshop")
        return seats

    def register(self, code, raw):
        capacity = self.capacity(code)
        attendee = identity(raw)
        existing = self.store.find(code, attendee)
        if existing is not None:
            return 200, {"attendee": attendee, "state": existing["state"]}
        occupied = count_confirmed(self.store.roster(code))
        state = "confirmed" if occupied < capacity else "waiting"
        self.store.add(code, attendee, state)
        return 201, {"attendee": attendee, "state": state}

    def cancel(self, code, raw):
        self.capacity(code)
        attendee = identity(raw)
        entry = self.store.find(code, attendee)
        if entry is None:
            raise RequestError(404, "not_registered")
        self.store.remove(entry["id"])
        return 200, {"cancelled": attendee, "promoted": None}

    def summary(self, code):
        self.capacity(code)
        raise RequestError(501, "summary_unavailable")
