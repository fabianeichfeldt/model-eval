#!/bin/bash
# cwd = run workspace. TASK_DIR = task directory. Restores the visible test, adds hidden regression tests; SCORE = pass fraction.
mkdir -p test
cp "$TASK_DIR/workspace/test/report.test.js" test/report.test.js
cp "$TASK_DIR/hidden/debug.hidden.test.js" test/zz-debug.hidden.test.js
out=$(node --test test/zz-debug.hidden.test.js 2>&1); vis=$(node --test test/report.test.js 2>&1); vrc=$?
rm -f test/zz-debug.hidden.test.js
total=$(grep -c '^test(' "$TASK_DIR/hidden/debug.hidden.test.js")
pass=$(echo "$out" | sed -n 's/^ℹ pass \([0-9]*\)/\1/p'); pass=${pass:-0}
failed=$(echo "$out" | sed -n 's/^✖ \(.*\) ([0-9.]*ms)$/\1/p' | awk '!s[$0]++' | head -10 | tr '\n' ';')
echo "hidden tests: $pass/$total passed; visible test rc=$vrc. failed: ${failed:-none}"
python3 -c "import sys; s=$pass/$total*(1 if $vrc==0 else 0.8); print(f'SCORE={s:.3f}'); sys.exit(0 if s>=0.8 else 1)"
