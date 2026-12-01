"""Small network helper used by the event application."""

import subprocess


def check_host(hostname: str) -> str:
    """Ping a host once and return the command output.

    SECURITY NOTE: This intentionally builds a shell command from user input
    so students can investigate and fix it.
    """
    command = f"ping -n 1 {hostname}"

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        timeout=5,
    )

    return result.stdout or result.stderr
