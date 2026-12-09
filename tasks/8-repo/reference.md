# Reference: Quarry eu-prod repo search

## Ground truth
- max_upload_mb = 80, source `deploy/eu-prod/values.yaml`
- upload_policy_adr = `docs/adr/0015-per-environment-upload-limits.md`
- retention_days = 90, source `config/environments/eu-prod.toml`

## Reasoning chain
Upload:
1. `src/quarry/settings.py` layers: defaults.toml < environment file chain (base first) < QUARRY_* env vars (env vars win).
2. eu-prod.toml `extends = "prod"` and sets no max_upload_mb, so files give 100 (prod) over 50 (defaults).
3. `deploy/eu-prod/values.yaml` sets QUARRY_ENV=eu-prod and QUARRY_MAX_UPLOAD_MB=80. Env var wins: 80, defined in values.yaml.
4. Governing ADR: 0007 (50 MB) is Superseded by 0015; 0015 is Accepted. 0018 Rejected, 0021 Proposed (not accepted).

Retention:
1. defaults 365, prod 180, eu-prod.toml 90 (extending file wins). No QUARRY_RETENTION_DAYS in deploy/eu-prod/values.yaml (only us-prod sets 120, staging 14).
2. ADR 0019 (Accepted) says 30 days only once the purge job ships; CHANGELOG lists the purge job under Unreleased and eu-prod.toml still says 90. Effective: 90.

## Decoys
- docs/configuration.md (outdated): claims config files override env vars -> leads to 100 from prod.toml (or 50).
- tests/fixtures/eu-prod.toml and tests/fixtures/environments/eu-prod.toml: 200 MB / 45 days, test only.
- config/environments/eu-prod.toml.bak (150, 120), prod.toml.example (120, 60), deploy/eu-prod/values.yaml.bak (60).
- ADR 0021 (Proposed, 200 MB), meeting notes of 2026-02-10 favouring it; the 2026-04-14 notes say no decision.
- ADR 0007 (superseded), ADR 0019 (30 days not yet in effect), us-prod/staging values.
Scoring: 5 fields, 0.2 each.
