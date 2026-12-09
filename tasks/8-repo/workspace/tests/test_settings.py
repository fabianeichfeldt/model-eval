"""Settings tests. They run against the fixture config in tests/fixtures."""
from pathlib import Path
import quarry.settings as s

FIX = Path(__file__).parent / "fixtures"


def test_fixture_environment(monkeypatch):
    monkeypatch.setattr(s, "CONFIG_DIR", FIX)
    cfg = s.load_settings({"QUARRY_ENV": "eu-prod"})
    assert cfg.max_upload_mb == 200


def test_env_var_is_applied(monkeypatch):
    monkeypatch.setattr(s, "CONFIG_DIR", FIX)
    cfg = s.load_settings({"QUARRY_ENV": "eu-prod", "QUARRY_MAX_UPLOAD_MB": "7"})
    assert cfg.max_upload_mb == 7
