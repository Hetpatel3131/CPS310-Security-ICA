"""Small network helper used by the event application."""

import socket


def check_host(hostname: str) -> str:
    """Resolve a hostname without passing user input to a system shell."""
    try:
        address = socket.gethostbyname(hostname)
        return f"{hostname} resolved to {address}"
    except socket.gaierror:
        return f"Could not resolve {hostname}"
