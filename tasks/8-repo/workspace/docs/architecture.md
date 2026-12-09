# Architecture

Quarry is a single Python process: API, ingest pipeline, search index and a job scheduler.
Blobs live in a blob store, metadata in SQL. See ADRs 0002 and 0003.
