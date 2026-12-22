"""In-process JSON API used by both the CLI and the tests."""
from .journal import Journal
from .service import Monitor


class API:
    def __init__(self):
        self.monitor = Monitor(Journal())

    def request(self, method, path, body=None, **query):
        parts = path.strip("/").split("/")
        if len(parts) < 3 or parts[0] != "workshops":
            return 404, {"error": "unknown_route"}
        workshop = parts[1]
        route = parts[2:]
        if method == "POST" and route == ["events"]:
            return self.monitor.ingest(workshop, body)
        if method == "GET" and len(route) == 2 and route[0] == "labs":
            return self.monitor.current(workshop, route[1])
        if method == "GET" and route == ["report"]:
            return self.monitor.report(workshop, query.get("through"))
        return 404, {"error": "unknown_route"}
