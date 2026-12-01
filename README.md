# Smart Campus Room Availability Checker

Small Python module that checks whether a room can be booked. Fictional data only.

## Setup
Requires Python 3.9+. No external dependencies.

## Run tests
    python -m unittest discover -s tests -v

## Acceptance criteria
- AC1 start time is in the future
- AC2 duration > 0 and <= 120 minutes
- AC3 overlapping bookings are unavailable
- AC4 blocked room is unavailable
- AC5 result is clear; bookings remain unchanged
- AC6 invalid inputs show understandable feedback
