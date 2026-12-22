from .support import Case, event


class ExtraPulse(Case):
    def test_tied_across_requests(self):
        self.send(event("a", 10))
        self.send(event("a", 10, "failed"))
        self.assertEqual(self.get("a"), (200, event("a", 10, "failed")))

    def test_earlier_after_later(self):
        self.send(event("a", 8), event("a", 4, "starting"), event("a", 2, "failed"))
        self.assertEqual(self.report(4), (200, {"total": 1, "ready": 0, "attention": ["a"]}))
        self.assertEqual(self.get("a"), (200, event("a", 8)))

    def test_invalid_batch_keeps_prior_state(self):
        self.send(event("a", 1))
        result = self.send(event("a", 4, "failed"), None, event("b", -1))
        self.assertEqual(result, (400, {"error": "invalid_event", "index": 1}))
        self.assertEqual(self.get("a"), (200, event("a", 1)))

    def test_malformed_timestamps(self):
        for bad in [False, 1.0, "5", None, -1]:
            self.assertEqual(self.send(event("x", bad)), (400, {"error": "invalid_event", "index": 0}))

    def test_empty_view(self):
        self.send(event("a", 1))
        expected = (200, {"total": 0, "ready": 0, "attention": []})
        self.assertEqual(self.report(0), expected)
        self.assertEqual(self.report(workshop="unseen"), expected)

    def test_zero_and_workshop_isolation(self):
        self.send(event("A", 0), event("a", 0, "failed"))
        self.send(event("a", 0), workshop="az")
        self.assertEqual(self.report(0), (200, {"total": 2, "ready": 1, "attention": ["a"]}))

    def test_same_time_in_batch_and_repeat_read(self):
        self.send(event("a", 1, "failed"), event("a", 1), event("a", 5, "starting"))
        expected = (200, {"total": 1, "ready": 1, "attention": []})
        self.assertEqual(self.report(1), expected)
        self.assertEqual(self.report(1), expected)
        self.assertEqual(self.report(), (200, {"total": 1, "ready": 0, "attention": ["a"]}))
