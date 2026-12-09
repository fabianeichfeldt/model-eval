# 0018. Per-tenant upload limits

Status: Rejected
Date: 2025-05-06

## Context
A customer asked for a higher limit than their neighbours.

## Decision
Proposal: store a limit per tenant in the database. Rejected: too much operational surface, use a separate deployment instead.

## Consequences
Customers with special needs get their own deployment.
