# 0011. Audit log format

Status: Accepted
Date: 2024-08-01

## Context
Auditors want a stable record.

## Decision
One JSON object per line with actor, action and time.

## Consequences
Log shipping is up to the operator.
