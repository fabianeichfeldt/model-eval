# 0019. Shorter retention in EU deployments

Status: Accepted
Date: 2025-08-26

## Context
Customers in the EU asked for shorter retention. Currently eu-prod keeps documents for 90 days.

## Decision
EU retention should move to 30 days once the purge job ships. Until then the configured value stays as it is.

## Consequences
Needs the purge job from the retention package; no config change before that.
