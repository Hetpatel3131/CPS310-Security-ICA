import socket

import pytest

from app import log_registration, main
from network_tools import check_host
from registration import parse_seat_count


@pytest.mark.parametrize('value', ['1+1', '2.5', '', '__import__("os").getcwd()'])
def test_seats_reject_expressions(value):
    with pytest.raises(ValueError, match='integer'):
        parse_seat_count(value)


def test_password_not_logged(capsys):
    log_registration('jordan@example.com', 'private-test-value')
    assert capsys.readouterr().out == 'REGISTRATION email=jordan@example.com\n'


def test_host_resolution(monkeypatch):
    monkeypatch.setattr(socket, 'gethostbyname', lambda host: '127.0.0.1')
    assert check_host('localhost') == 'localhost resolved to 127.0.0.1'


def test_host_failure(monkeypatch):
    def fail(host):
        raise socket.gaierror('unresolved')
    monkeypatch.setattr(socket, 'gethostbyname', fail)
    assert check_host('invalid') == 'Could not resolve invalid'


def test_registration_flow_does_not_collect_or_store_code(tmp_path, monkeypatch, capsys):
    import json
    (tmp_path / 'events.json').write_text('[{"name":"Workshop","location":"Campus"}]')
    monkeypatch.chdir(tmp_path)
    answers = iter(['Jordan', 'jordan@example.com', 'private-test-value', '1', '2', ''])
    prompts = []
    def answer(prompt):
        prompts.append(prompt)
        return next(answers)
    monkeypatch.setattr('builtins.input', answer)
    main()
    saved = json.loads((tmp_path / 'registrations.json').read_text())
    assert saved == [{'name': 'Jordan', 'email': 'jordan@example.com', 'event': 'Workshop', 'seats': 2}]
    assert not any('check-in' in prompt.lower() for prompt in prompts)
    assert 'private-test-value' not in capsys.readouterr().out
