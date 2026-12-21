from tests.support import DeskCase


class TicketChecks(DeskCase):
    def test_1_normalized_retry(self):
        self.join("jo")
        self.assertEqual(self.join("  Jo "), (200, {"attendee": "jo", "state": "confirmed"}))

    def test_1_two_workshops(self):
        self.join("jo", "etl")
        self.join("pat", "logs")
        self.assertEqual(self.join("jo", "logs"), (201, {"attendee": "jo", "state": "waiting"}))

    def test_2_promote_oldest(self):
        for name in ["jo", "pat", "zoe", "amy"]:
            self.join(name)
        self.assertEqual(self.leave("pat"), (200, {"cancelled": "pat", "promoted": "zoe"}))

    def test_2_promotion_is_persisted(self):
        self.join("jo", "logs")
        self.join("pat", "logs")
        self.leave("jo", "logs")
        self.assertEqual(self.join("pat", "logs"), (200, {"attendee": "pat", "state": "confirmed"}))

    def test_3_empty_summary(self):
        self.assertEqual(self.report(), (200, {
            "workshop": "etl", "capacity": 2, "confirmed": 0,
            "available": 2, "waitlist": [],
        }))

    def test_3_full_summary(self):
        for name in ["jo", "zoe", "amy"]:
            self.join(name, "logs")
        self.assertEqual(self.report("logs"), (200, {
            "workshop": "logs", "capacity": 1, "confirmed": 1,
            "available": 0, "waitlist": ["zoe", "amy"],
        }))
