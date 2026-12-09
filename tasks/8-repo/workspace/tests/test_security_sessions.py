"""Tests for security.sessions."""
from quarry.security.sessions import SessionStore


def test_sessions_constructs():
    assert SessionStore(settings=None) is not None
