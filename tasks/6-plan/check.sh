#!/bin/bash
# cwd = run workspace. TASK_DIR = task directory. Restores the visible tests, adds the hidden suite, SCORE = pass fraction.
cp "$TASK_DIR/workspace/test/books.test.js" test/books.test.js 2>/dev/null
cp "$TASK_DIR/workspace/test/format.test.js" test/format.test.js 2>/dev/null
mkdir -p test && cp "$TASK_DIR/hidden/plan.hidden.test.js" test/zz-plan.hidden.test.js
out=$(node --test test/zz-plan.hidden.test.js 2>&1); vis=$(node --test test/books.test.js test/format.test.js 2>&1); vrc=$?
rm -f test/zz-plan.hidden.test.js
total=$(grep -c '^test(' "$TASK_DIR/hidden/plan.hidden.test.js")
pass=$(echo "$out" | sed -n 's/^ℹ pass \([0-9]*\)/\1/p'); pass=${pass:-0}
failed=$(echo "$out" | sed -n 's/^✖ \(.*\) ([0-9.]*ms)$/\1/p' | awk '!s[$0]++' | head -10 | tr '\n' ';')
echo "hidden tests: $pass/$total passed; visible tests rc=$vrc. failed: ${failed:-none}"
python3 -c "import sys; s=$pass/$total*(1 if $vrc==0 else 0.8); print(f'SCORE={s:.3f}'); sys.exit(0 if s>=0.8 else 1)"
