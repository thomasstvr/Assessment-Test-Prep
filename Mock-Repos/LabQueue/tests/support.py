import unittest

from labqueue.api import API
from labqueue.store import connect


class DeskCase(unittest.TestCase):
    def setUp(self):
        db = connect()
        self.addCleanup(db.close)
        self.api = API(db)

    def join(self, attendee, code="etl"):
        return self.api.request("POST", f"/workshops/{code}/registrations",
                                {"attendee": attendee})

    def leave(self, attendee, code="etl"):
        return self.api.request("DELETE", f"/workshops/{code}/registrations",
                                {"attendee": attendee})

    def report(self, code="etl"):
        return self.api.request("GET", f"/workshops/{code}/summary")
