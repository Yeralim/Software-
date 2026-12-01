"""Smart Campus Room Availability Checker (fictional data only)."""
from datetime import timedelta

MAX_DURATION_MIN = 120


def validate_request(start, duration_min, now):
    """Return (is_valid, message). Covers AC1, AC2, AC6."""
    if start <= now:
        return False, "Start time must be in the future."
    if duration_min <= 0:
        return False, "Invalid duration."
    if duration_min > MAX_DURATION_MIN:
        return False, (
            f"Duration must be between 1 and {MAX_DURATION_MIN} minutes. "
            f"You entered {duration_min}."
    )
    return True, ""


def check_availability(bookings, blocked_rooms, room, start, duration_min, now):
    """Check a room request. Never modifies `bookings` (AC5).

    bookings: list of dicts {"room": str, "start": datetime, "end": datetime}
    """
    ok, message = validate_request(start, duration_min, now)
    if not ok:
        return {"available": False, "reason": message}
    if room in blocked_rooms:
        return {"available": False, "reason": "Room is blocked."}
    end = start + timedelta(minutes=duration_min)
    for b in bookings:
        if b["room"] == room and start < b["end"] and end > b["start"]:
            return {"available": False, "reason": "Room is already booked for this time."}
    return {"available": True, "reason": "Room is available."}
