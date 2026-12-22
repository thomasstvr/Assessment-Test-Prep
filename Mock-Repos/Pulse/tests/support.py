import unittest
from pulse.api import API


def event(lab, at, state="ready"):
    return {"lab": lab, "at": at, "state": state}


class Case(unittest.TestCase):
    def setUp(self):
        self.api = API()

    def send(self, *events, workshop="tx"):
        return self.api.request("POST", f"/workshops/{workshop}/events", list(events))

    def get(self, lab, workshop="tx"):
        return self.api.request("GET", f"/workshops/{workshop}/labs/{lab}")

    def report(self, through=None, workshop="tx"):
        return self.api.request("GET", f"/workshops/{workshop}/report", through=through)
