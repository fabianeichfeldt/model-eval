"""Tests for search.ranking."""
from quarry.search.ranking import Ranker


def test_ranking_constructs():
    assert Ranker(settings=None) is not None
