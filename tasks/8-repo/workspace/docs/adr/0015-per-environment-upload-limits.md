# 0015. Per-environment upload limits

Status: Accepted
Date: 2025-01-21

## Context
One global limit no longer fits: small installs need a low one, hosted deployments a higher one. Supersedes 0007.

## Decision
The upload size limit is chosen per environment. config/defaults.toml holds the fallback and each environment file or deployment may set its own value. There is no global cap other than what the operator configures.

## Consequences
Operators must check the value of their own deployment.
