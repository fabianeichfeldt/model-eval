# 0010. Chunked upload protocol

Status: Accepted
Date: 2024-07-09

## Context
Browsers time out on slow links.

## Decision
Clients may upload in chunks; the server reassembles them. The size limit applies to the reassembled file.

## Consequences
More server state during an upload.
