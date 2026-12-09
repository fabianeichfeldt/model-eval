# 0002. SQLite for single node, Postgres for clusters

Status: Accepted
Date: 2024-01-30

## Context
Small installs should need no database server.

## Decision
SQLite by default, Postgres when `database_url` says so.

## Consequences
Two SQL dialects to test.
