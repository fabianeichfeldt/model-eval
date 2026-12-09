"""Tests for storage.blobs."""
from quarry.storage.blobs import BlobStore


def test_blobs_constructs():
    assert BlobStore(settings=None) is not None
