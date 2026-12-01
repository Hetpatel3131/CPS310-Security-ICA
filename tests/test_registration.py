import pytest

from registration import create_registration, parse_seat_count


def test_parse_seat_count_valid_integer():
    assert parse_seat_count("2") == 2


def test_parse_seat_count_rejects_zero():
    with pytest.raises(ValueError):
        parse_seat_count("0")


def test_parse_seat_count_rejects_too_many():
    with pytest.raises(ValueError):
        parse_seat_count("7")


def test_create_registration_contains_expected_fields():
    registration = create_registration(
        name="Jordan Lee",
        email="jordan@example.com",
        event_name="Coding Workshop",
        seats=2,
        check_in_code="STUDENT25",
    )

    assert registration["name"] == "Jordan Lee"
    assert registration["email"] == "jordan@example.com"
    assert registration["event"] == "Coding Workshop"
    assert registration["seats"] == 2
    assert registration["check_in_code"] == "STUDENT25"
