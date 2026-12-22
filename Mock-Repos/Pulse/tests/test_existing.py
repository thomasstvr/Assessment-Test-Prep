from .support import Case, event


class Existing(Case):
    def test_batch_count(self):
        self.assertEqual(self.send(event("a", 1), event("a", 1)), (202, {"accepted": 2}))

    def test_workshops(self):
        self.send(event("a", 1))
        self.assertEqual(self.get("a", "az"), (404, {"error": "missing_lab"}))

    def test_trim(self):
        self.send(event(" A ", 0))
        self.assertEqual(self.get("A"), (200, event("A", 0)))

    def test_invalid_batch(self):
        self.assertEqual(self.send(), (400, {"error": "invalid_batch"}))

    def test_invalid_event(self):
        self.assertEqual(self.send(event("z", -1)), (400, {"error": "invalid_event", "index": 0}))

    def test_newer_update(self):
        self.send(event("a", 1), event("a", 2, "failed"))
        self.assertEqual(self.get("a"), (200, event("a", 2, "failed")))
