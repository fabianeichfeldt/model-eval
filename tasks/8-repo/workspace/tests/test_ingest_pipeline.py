"""Tests for ingest.pipeline."""
from quarry.ingest.pipeline import IngestPipeline


def test_pipeline_constructs():
    assert IngestPipeline(settings=None) is not None
