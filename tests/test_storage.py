from storage import load_registrations, save_registration


def test_load_registrations_returns_empty_list_for_missing_file(tmp_path):
    path = tmp_path / "registrations.json"
    assert load_registrations(path) == []


def test_save_registration_appends_record(tmp_path):
    path = tmp_path / "registrations.json"

    registration = {
        "name": "Jordan Lee",
        "email": "jordan@example.com",
        "event": "Career Fair",
        "seats": 1,
        "check_in_code": "ABC123",
    }

    save_registration(registration, path)

    assert load_registrations(path) == [registration]
