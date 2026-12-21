"""Transport-independent API. Dispatch owns the transaction boundary."""
from .service import Desk, RequestError
from .store import Store


class API:
    def __init__(self, db):
        self.db = db
        self.desk = Desk(Store(db))

    def request(self, method, path, body=None):
        parts = path.strip("/").split("/")
        if len(parts) != 3 or parts[0] != "workshops":
            return 404, {"error": "unknown_route"}
        _, code, resource = parts
        attendee = body.get("attendee") if isinstance(body, dict) else None
        try:
            with self.db:
                if resource == "registrations":
                    if method == "POST":
                        return self.desk.register(code, attendee)
                    if method == "DELETE":
                        return self.desk.cancel(code, attendee)
                if resource == "summary" and method == "GET":
                    return self.desk.summary(code)
                return 404, {"error": "unknown_route"}
        except RequestError as exc:
            return exc.status, {"error": exc.reason}
