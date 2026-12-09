# 0003. Content-addressed blob storage

Status: Accepted
Date: 2024-02-14

## Context
Identical files should be stored once.

## Decision
Blobs are keyed by SHA-256.

## Consequences
Deduplication for free; deleting needs reference counting.
