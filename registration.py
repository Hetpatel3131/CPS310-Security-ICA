"""Registration-related helpers."""


def parse_seat_count(value: str) -> int:
    """Convert user-entered seat text into a validated integer."""
    try:
        seats = int(value)
    except ValueError as exc:
        raise ValueError("Seat count must be an integer.") from exc

    if seats < 1 or seats > 6:
        raise ValueError("Seat count must be between 1 and 6.")

    return seats


def create_registration(
    name: str,
    email: str,
    event_name: str,
    seats: int,
) -> dict:
    """Create a registration record containing only required information."""
    return {
        "name": name,
        "email": email,
        "event": event_name,
        "seats": seats,
    }
