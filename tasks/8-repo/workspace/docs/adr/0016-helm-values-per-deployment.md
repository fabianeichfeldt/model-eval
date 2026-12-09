# 0016. Helm values per deployment

Status: Accepted
Date: 2025-02-18

## Context
Deployment settings were scattered.

## Decision
Each deployment has a directory under deploy/ with its values file.

## Consequences
Duplication between deployments is accepted.
