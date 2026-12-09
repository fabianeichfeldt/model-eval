"""Tests for api.upload."""
from quarry.api.upload import UploadEndpoint


def test_upload_constructs():
    assert UploadEndpoint(settings=None) is not None


def test_upload_limit_uses_settings(settings_factory):
    ep = UploadEndpoint(settings_factory(max_upload_mb=2))
    assert ep.accepts(2 * 1024 * 1024)
    assert not ep.accepts(2 * 1024 * 1024 + 1)
