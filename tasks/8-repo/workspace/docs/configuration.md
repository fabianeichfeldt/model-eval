# Configuration

Quarry reads `config/defaults.toml` and then the environment file for the
current environment (set `QUARRY_ENV`).

## Precedence

Values in the config files override environment variables. If you set
`QUARRY_MAX_UPLOAD_MB` but the environment file also sets `max_upload_mb`,
the file wins. Use environment variables only for settings that no file sets.

## Common settings

| Key | Meaning | Default |
|---|---|---|
| max_upload_mb | largest accepted upload | 50 |
| retention_days | days before documents expire | 365 |
| thumbnail_size | thumbnail edge in pixels | 256 |
| ocr_enabled | send documents to the OCR worker | false |
