#!/bin/bash
# cwd = run workspace. TASK_DIR = task directory. Runs the hidden test suite against billing.ts; SCORE = pass fraction.
[ -f billing.ts ] || { echo "no billing.ts"; echo "SCORE=0.000"; exit 1; }
cp "$TASK_DIR/workspace/billing.test.ts" billing.test.ts
cp "$TASK_DIR/hidden/billing.hidden.test.ts" .billing.hidden.test.ts
out=$(node --test .billing.hidden.test.ts 2>&1)
rm -f .billing.hidden.test.ts
pass=$(echo "$out" | sed -n 's/^ℹ pass \([0-9]*\)/\1/p'); fail=$(echo "$out" | sed -n 's/^ℹ fail \([0-9]*\)/\1/p')
pass=${pass:-0}; fail=${fail:-0}; total=$((pass + fail))
[ "$total" -gt 0 ] || { echo "hidden suite did not run: $(echo "$out" | grep -m1 -iE 'error' | cut -c1-200)"; echo "SCORE=0.000"; exit 1; }
failed=$(echo "$out" | sed -n 's/^✖ \(.*\) ([0-9.]*ms)$/\1/p' | awk '!s[$0]++' | head -12 | tr '\n' ';')
echo "hidden tests: $pass/$total passed. failed: ${failed:-none}"
python3 -c "import sys; s=$pass/36; print(f'SCORE={s:.3f}'); sys.exit(0 if s>=0.8 else 1)"
