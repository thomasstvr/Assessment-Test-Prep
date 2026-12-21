from tests.support import DeskCase


class ExistingBehavior(DeskCase):
    def test_seats_fill_before_waitlist(self):
        for name, expected in [("jo", "confirmed"), ("pat", "confirmed"), ("al", "waiting")]:
            self.assertEqual(self.join(name), (201, {"attendee": name, "state": expected}))

    def test_exact_retry_does_not_take_another_seat(self):
        self.join("jo")
        self.assertEqual(self.join("jo"), (200, {"attendee": "jo", "state": "confirmed"}))
        self.assertEqual(self.join("pat")[1]["state"], "confirmed")

    def test_bad_identity(self):
        for raw in [None, "  ", 42]:
            self.assertEqual(self.join(raw), (400, {"error": "invalid_attendee"}))

    def test_unknown_workshop(self):
        self.assertEqual(self.join("jo", "missing"), (404, {"error": "unknown_workshop"}))

    def test_cancel_without_queue(self):
        self.join("jo")
        self.assertEqual(self.leave("jo"), (200, {"cancelled": "jo", "promoted": None}))
        self.assertEqual(self.leave("jo"), (404, {"error": "not_registered"}))

    def test_waiter_cancellation_frees_no_seat(self):
        for name in ["jo", "pat", "al"]:
            self.join(name, "logs")
        self.assertEqual(self.leave("pat", "logs"), (200, {"cancelled": "pat", "promoted": None}))
        self.assertEqual(self.join("al", "logs"), (200, {"attendee": "al", "state": "waiting"}))
