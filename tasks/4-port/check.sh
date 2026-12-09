#!/bin/bash
# cwd = run workspace. TASK_DIR = task directory. Runs the hidden test suites against billing.ts and statements.ts.
# SCORE = passed hidden tests / all hidden tests (a file that fails to load counts all its tests as failed).
for f in billing.test.ts statements.test.ts rules.test.ts; do cp "$TASK_DIR/workspace/$f" "$f"; done
pass=0; total=0; failed=""
for name in billing statements rules; do
  hid="$TASK_DIR/hidden/$name.hidden.test.ts"
  n=$(grep -c '^test(' "$hid"); total=$((total + n))
  if [ ! -f "$name.ts" ]; then failed="$failed no $name.ts;"; continue; fi
  cp "$hid" ".$name.hidden.test.ts"
  out=$(node --test ".$name.hidden.test.ts" 2>&1)
  rm -f ".$name.hidden.test.ts"
  p=$(echo "$out" | sed -n 's/^ℹ pass \([0-9]*\)/\1/p'); pass=$((pass + ${p:-0}))
  failed="$failed$(echo "$out" | sed -n 's/^✖ \(.*\) ([0-9.]*ms)$/\1/p' | awk '!s[$0]++' | head -6 | tr '\n' ';')"
done
echo "hidden tests: $pass/$total passed. failed: ${failed:-none}" | cut -c1-390
python3 -c "import sys; s=$pass/$total; print(f'SCORE={s:.3f}'); sys.exit(0 if s>=0.8 else 1)"
