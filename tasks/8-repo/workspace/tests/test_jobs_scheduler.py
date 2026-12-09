"""Tests for jobs.scheduler."""
from quarry.jobs.scheduler import Scheduler


def test_scheduler_constructs():
    assert Scheduler(settings=None) is not None
