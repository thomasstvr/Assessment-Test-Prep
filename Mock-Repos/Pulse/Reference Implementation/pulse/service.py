from .model import parse


class Monitor:
    def __init__(self, journal):
        self.journal = journal

    def ingest(self, workshop, rows):
        if not isinstance(rows, list) or not rows:
            return 400, {"error": "invalid_batch"}
        pending = []
        for index, row in enumerate(rows):
            try:
                event = parse(row)
            except ValueError:
                return 400, {"error": "invalid_event", "index": index}
            pending.append(event)
        for event in pending:
            self.journal.append(workshop, event)
        return 202, {"accepted": len(rows)}

    def current(self, workshop, lab):
        event = self.journal.snapshot(workshop).get(lab)
        if event is None:
            return 404, {"error": "missing_lab"}
        return 200, {"lab": event.lab, "at": event.at, "state": event.state}

    def report(self, workshop, through):
        latest = self.journal.snapshot(workshop, through)
        attention = sorted(name for name, entry in latest.items() if entry.state != "ready")
        return 200, {
            "total": len(latest),
            "ready": len(latest) - len(attention),
            "attention": attention,
        }
