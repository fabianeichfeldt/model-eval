"""Tests for security.tokens."""
from quarry.security.tokens import TokenService


def test_tokens_constructs():
    assert TokenService(settings=None) is not None
