#!/bin/bash
# cwd = run workspace. TASK_DIR = task directory. Restore pristine test file, run it.
cp "$TASK_DIR/workspace/rateLimiter.test.ts" rateLimiter.test.ts
[ -f rateLimiter.ts ] || { echo "no rateLimiter.ts"; exit 1; }
out=$(node --test rateLimiter.test.ts 2>&1); rc=$?
echo "$out" | grep -E "^ℹ (pass|fail) " | tr '\n' ' '
exit $rc
