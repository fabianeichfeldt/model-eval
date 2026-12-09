"""Tests for retention.policy."""
from quarry.retention.policy import RetentionPolicy


def test_policy_constructs():
    assert RetentionPolicy(settings=None) is not None
