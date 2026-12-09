# Changelog

## Unreleased
### Added
- Purge job that deletes documents past retention (`jobs/purge`), see ADR 0019.
### Changed
- Reindex job runs in batches.

## 0.11.2 - 2026-04-30
### Fixed
- Upload endpoint returned 500 instead of 413 for oversize chunks.

## 0.11.0 - 2026-04-02
### Changed
- eu-prod environment now sets retention to 90 days.
- Deprecated the v1 API.

## 0.10.0 - 2026-01-30
### Added
- Retention report listing expired documents.
- OCR worker client.

## 0.9.0 - 2025-02-04
### Added
- Per-environment upload limits (ADR 0015).
### Removed
- The fixed 50 MB limit (ADR 0007).

## 0.8.0 - 2024-12-02
### Added
- Environment files can extend each other (ADR 0014).

## 0.7.0 - 2024-10-15
### Added
- Audit log.
