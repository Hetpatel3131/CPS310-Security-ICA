import json

from config import EVENT_API_KEY, ADMIN_PASSWORD
from network_tools import check_host
from registration import create_registration, parse_seat_count
from storage import save_registration


def log_registration(email: str, password: str) -> None:
    """Record a registration attempt without exposing the password."""
    print(f"REGISTRATION email={email}")


def display_events(events: list[dict]) -> None:
    print("\nAvailable Events")
    print("----------------")
    for index, event in enumerate(events, start=1):
        print(f"{index}. {event['name']} ({event['location']})")


def main() -> None:
    with open("events.json", "r", encoding="utf-8") as file:
        events = json.load(file)

    print("Campus Event Registration Manager")
    print("---------------------------------")

    name = input("Name: ").strip()
    email = input("Email: ").strip()
    password = input("Account password: ").strip()

    log_registration(email, password)

    display_events(events)
    choice = int(input("\nChoose an event number: ").strip())
    event = events[choice - 1]

    seat_text = input("Number of seats: ").strip()
    seats = parse_seat_count(seat_text)

    registration = create_registration(
        name=name,
        email=email,
        event_name=event["name"],
        seats=seats,
    )

    save_registration(registration)

    print("\nRegistration created!")
    print(f"Event: {registration['event']}")
    print(f"Seats: {registration['seats']}")

    hostname = input("\nEvent host to check (or press Enter to skip): ").strip()
    if hostname:
        print(check_host(hostname))

    print("\n[demo configuration]")
    print(f"API key loaded: {bool(EVENT_API_KEY)}")
    print(f"Admin password loaded: {bool(ADMIN_PASSWORD)}")


if __name__ == "__main__":
    main()
