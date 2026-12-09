#!/bin/bash
# cwd = run workspace. TASK_DIR = task directory. Restore pristine tests, run them.
cp "$TASK_DIR/workspace/calc.test.js" calc.test.js
out=$(node --test 2>&1); rc=$?
echo "$out" | grep -E "^ℹ (pass|fail) " | tr '\n' ' '
exit $rc
