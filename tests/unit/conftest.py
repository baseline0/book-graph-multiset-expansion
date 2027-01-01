"""Hermetic unit-test guard: forbid real subprocesses and network sockets in tests/unit/."""

from __future__ import annotations

import socket
import subprocess

import pytest


@pytest.fixture(autouse=True)
def unit_tests_spawn_nothing(monkeypatch: pytest.MonkeyPatch) -> None:
    """A unit test may not start a process or open a socket. Mock the call or move to tests/integration."""

    def refuse(*_args: object, **_kwargs: object) -> None:
        raise AssertionError(
            "unit test attempted a real process or socket; mock the call or move the test to tests/integration"
        )

    monkeypatch.setattr(subprocess.Popen, "__init__", refuse)
    monkeypatch.setattr(socket.socket, "connect", refuse)
