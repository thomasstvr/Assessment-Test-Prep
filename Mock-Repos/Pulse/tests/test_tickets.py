from .support import Case, event


class LateEvents(Case):
    def test_same_batch(self):
        self.send(event("west", 13), event("west", 4, "starting"))
        self.assertEqual(self.get("west"), (200, event("west", 13)))

    def test_separate_batches(self):
        self.send(event("a", 5, "failed"))
        self.send(event("b", 8), event("a", 1))
        self.assertEqual(self.get("a"), (200, event("a", 5, "failed")))


class Batches(Case):
    def test_invalid_tail(self):
        result = self.send(event("new", 3), event("old", 2, "broken"))
        self.assertEqual(result, (400, {"error": "invalid_event", "index": 1}))
        self.assertEqual(self.get("new"), (404, {"error": "missing_lab"}))

    def test_timestamp_type(self):
        self.assertEqual(self.send(event("a", True)), (400, {"error": "invalid_event", "index": 0}))


class Reports(Case):
    def test_cutoff(self):
        self.send(event("a", 3, "starting"), event("a", 5), event("b", 4))
        self.assertEqual(self.report(4), (200, {"total": 2, "ready": 1, "attention": ["a"]}))

    def test_order(self):
        self.send(event("z", 1, "failed"), event("a", 3, "starting"), event("b", 6))
        self.assertEqual(self.report(), (200, {"total": 3, "ready": 1, "attention": ["a", "z"]}))
