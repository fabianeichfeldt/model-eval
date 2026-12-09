# 0012. API tokens are stored hashed

Status: Accepted
Date: 2024-09-03

## Context
A database leak must not leak tokens.

## Decision
Store argon2 hashes only.

## Consequences
Tokens cannot be shown again.
