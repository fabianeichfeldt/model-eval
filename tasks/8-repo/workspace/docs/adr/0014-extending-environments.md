# 0014. Environment files may extend each other

Status: Accepted
Date: 2024-11-05

## Context
prod and eu-prod were copies with small differences.

## Decision
An environment file may name a parent with `extends`.

## Consequences
Reading a value can need two files.
