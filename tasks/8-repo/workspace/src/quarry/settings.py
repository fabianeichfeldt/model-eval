"""Settings loading.

Values are layered, later layers replace earlier ones:
  1. config/defaults.toml
  2. the environment file named by QUARRY_ENV, with its `extends` chain
     applied base first, so the extending file wins over its parent
  3. QUARRY_* environment variables
"""
import os
import tomllib
from dataclasses import dataclass, fields
from pathlib import Path

ENV_PREFIX = "QUARRY_"
CONFIG_DIR = Path(os.environ.get("QUARRY_CONFIG_DIR", Path(__file__).resolve().parents[2] / "config"))


@dataclass
class Settings:
    environment: str = "dev"
    max_upload_mb: int = 50
    retention_days: int = 365
    thumbnail_size: int = 256
    ocr_enabled: bool = False
    audit_log: bool = True
    session_ttl_minutes: int = 60
    search_page_size: int = 25
    storage_backend: str = "local"
    log_level: str = "info"
    database_url: str = "sqlite:///quarry.db"


def _read(path):
    with open(path, "rb") as fh:
        return tomllib.load(fh)


def _environment_chain(name):
    """Return the parsed environment files, base first."""
    chain, seen = [], set()
    while name:
        if name in seen:
            raise ValueError(f"extends cycle at {name}")
        seen.add(name)
        data = _read(CONFIG_DIR / "environments" / f"{name}.toml")
        chain.append(data)
        name = data.get("extends")
    chain.reverse()
    return chain


def _coerce(value, like):
    if isinstance(like, bool):
        return str(value).lower() in ("1", "true", "yes", "on")
    if isinstance(like, int):
        return int(value)
    return str(value)


def load_settings(environ=None):
    environ = os.environ if environ is None else environ
    env_name = environ.get(ENV_PREFIX + "ENV", "dev")
    merged = _read(CONFIG_DIR / "defaults.toml")
    for layer in _environment_chain(env_name):
        merged.update({k: v for k, v in layer.items() if k != "extends"})
    settings = Settings(environment=env_name)
    for f in fields(Settings):
        if f.name in merged:
            setattr(settings, f.name, merged[f.name])
        raw = environ.get(ENV_PREFIX + f.name.upper())
        if raw is not None:
            setattr(settings, f.name, _coerce(raw, getattr(settings, f.name)))
    return settings
