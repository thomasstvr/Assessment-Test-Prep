"""Copy into your own tests directory after the timed attempt."""
from tests.support import DeskCase


class FollowUp(DeskCase):
    def test_retry_while_waiting_keeps_original_position(self):
        for name in ["host", "z", "a"]:
            self.join(name, "logs")
        self.assertEqual(self.join(" Z ", "logs"), (200, {"attendee": "z", "state": "waiting"}))
        self.assertEqual(self.leave("host", "logs")[1]["promoted"], "z")

    def test_cancel_elsewhere_preserves_real_booking(self):
        self.join("riley")
        self.assertEqual(self.leave("riley", "logs"), (404, {"error": "not_registered"}))
        self.assertEqual(self.join("riley")[0], 200)

    def test_bad_delete_and_missing_body(self):
        self.assertEqual(self.leave([]), (400, {"error": "invalid_attendee"}))
        self.assertEqual(self.api.request("POST", "/workshops/logs/registrations"),
                         (400, {"error": "invalid_attendee"}))

    def test_unknown_workshop_has_priority(self):
        for response in (self.join(None, "nope"), self.leave(" ", "nope"), self.report("nope")):
            self.assertEqual(response, (404, {"error": "unknown_workshop"}))

    def test_promote_only_local_oldest_and_rejoin_at_back(self):
        for name in ["alex", "taylor"]:
            self.join(name, "logs")
        for name in ["sam", "alex", "zoe", "bee"]:
            self.join(name)
        self.assertEqual(self.leave(" ALEX "), (200, {"cancelled": "alex", "promoted": "zoe"}))
        self.assertEqual(self.join("alex"), (201, {"attendee": "alex", "state": "waiting"}))
        self.assertEqual(self.report()[1]["waitlist"], ["bee", "alex"])
        self.assertEqual(self.report("logs")[1]["waitlist"], ["taylor"])

    def test_two_consecutive_cancellations(self):
        for name in ["jo", "pat", "sam"]:
            self.join(name, "logs")
        for departing, promoted in [("jo", "pat"), ("pat", "sam")]:
            self.assertEqual(self.leave(departing, "logs")[1]["promoted"], promoted)
        self.assertEqual(self.join("sam", "logs"), (200, {"attendee": "sam", "state": "confirmed"}))

    def test_read_twice_after_vacancy(self):
        self.join("a")
        self.join("b")
        self.leave("a")
        expected = (200, {"workshop": "etl", "capacity": 2, "available": 1,
                          "confirmed": 1, "waitlist": []})
        self.assertEqual(self.report(), expected)
        self.assertEqual(self.report(), expected)

    def test_first_registration_normalizes_and_keeps_internal_spaces(self):
        self.assertEqual(self.join("  R2  D2  "), (201, {"attendee": "r2  d2", "state": "confirmed"}))
        self.assertEqual(self.leave("R2  d2"), (200, {"cancelled": "r2  d2", "promoted": None}))
