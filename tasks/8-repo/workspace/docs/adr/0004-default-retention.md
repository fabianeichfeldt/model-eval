# 0004. Default retention of 365 days

Status: Accepted
Date: 2024-03-02

## Context
Operators need a sane default before they tune anything.

## Decision
`retention_days` defaults to 365 in config/defaults.toml.

## Consequences
Deployments override it where law or contract demands.
