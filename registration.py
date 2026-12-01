"""Registration-related helpers."""


def parse_seat_count(value: str) -> int:
    """Convert user-entered seat text into a number.

    SECURITY NOTE: This intentionally uses an unsafe approach so students
    can investigate it with Bandit.
    """
    seats = eval(value)

    if not isinstance(seats, int):
        raise ValueError("Seat count must be an integer.")

    if seats < 1 or seats > 6:
        raise ValueError("Seat count must be between 1 and 6.")

    return seats


def create_registration(
    name: str,
    email: str,
    event_name: str,
    seats: int,
    check_in_code: str = "",
) -> dict:
    """Create a registration record."""
    return {
        "name": name,
        "email": email,
        "event": event_name,
        "seats": seats,
        # PRIVACY NOTE: This value is intentionally stored even though the
        # application does not need it after the registration is created.
        "check_in_code": check_in_code,
    }
