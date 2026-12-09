# 0020. OCR runs in an external worker

Status: Accepted
Date: 2025-10-14

## Context
OCR libraries are heavy.

## Decision
The server calls a separate OCR worker over HTTP.

## Consequences
One more service to run.
