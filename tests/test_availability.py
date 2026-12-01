import copy
import unittest
from datetime import datetime, timedelta

from availability import check_availability

NOW = datetime(2026, 12, 1, 9, 0)
START = datetime(2026, 12, 2, 10, 0)
BOOKINGS = [{"room": "A101", "start": START, "end": START + timedelta(minutes=60)}]
BLOCKED = {"B202"}


def run(room="C303", start=START, dur=60):
    return check_availability(BOOKINGS, BLOCKED, room, start, dur, NOW)


class TestAvailability(unittest.TestCase):
    def test_past_start_invalid(self):
        self.assertFalse(run(start=NOW - timedelta(minutes=5))["available"])

    def test_duration_zero_invalid(self):
        self.assertFalse(run(dur=0)["available"])

    def test_duration_120_valid(self):
        self.assertTrue(run(dur=120)["available"])

    def test_duration_121_invalid(self):
        self.assertFalse(run(dur=121)["available"])
        
    def test_duration_121_message(self):
        r = run(dur=121)
        self.assertFalse(r["available"])
        self.assertEqual(
            r["reason"], "Duration must be between 1 and 120 minutes. You entered 121."
        )
        
    def test_overlap_unavailable(self):
        self.assertFalse(run(room="A101", start=START + timedelta(minutes=30))["available"])

    def test_blocked_room_unavailable(self):
        self.assertFalse(run(room="B202")["available"])

    def test_adjacent_interval_available(self):
        self.assertTrue(run(room="A101", start=START + timedelta(minutes=60))["available"])

    def test_bookings_unchanged(self):
        before = copy.deepcopy(BOOKINGS)
        run(room="A101")
        run(dur=121)
        self.assertEqual(before, BOOKINGS)


if __name__ == "__main__":
    unittest.main()
