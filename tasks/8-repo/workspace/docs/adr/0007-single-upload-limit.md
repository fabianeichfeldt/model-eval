# 0007. Single upload limit of 50 MB

Status: Superseded by 0015
Date: 2024-04-18

## Context
Large uploads exhausted memory on small installs.

## Decision
All deployments reject uploads above 50 MB.

## Consequences
Simple, but too tight for the larger hosted deployments.
