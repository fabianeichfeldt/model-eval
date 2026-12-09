"""Tests for api.routes."""
from quarry.api.routes import Routes


def test_routes_constructs():
    assert Routes(settings=None) is not None
