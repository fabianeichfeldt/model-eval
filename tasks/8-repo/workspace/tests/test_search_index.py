"""Tests for search.index."""
from quarry.search.index import SearchIndex


def test_index_constructs():
    assert SearchIndex(settings=None) is not None
