#!/bin/bash
# cwd = run workspace (tests written by the agent in test_splitter.py). TASK_DIR = task directory.
# Pass = the suite passes on the fixed implementation AND fails on the buggy one.
[ -f test_splitter.py ] || { echo "no test_splitter.py"; exit 1; }
n=$(grep -cE "def test_" test_splitter.py); [ "$n" -ge 3 ] || { echo "only $n tests"; exit 1; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir "$T/fixed" "$T/buggy"
cp test_splitter.py "$T/fixed/"; cp test_splitter.py "$T/buggy/"
cp "$TASK_DIR/hidden/splitter_fixed.py" "$T/fixed/splitter.py"
cp "$TASK_DIR/hidden/splitter_buggy.py" "$T/buggy/splitter.py"
(cd "$T/fixed" && python3 -m unittest test_splitter >/dev/null 2>&1); f=$?
(cd "$T/buggy" && python3 -m unittest test_splitter >/dev/null 2>&1); b=$?
echo "tests=$n fixed_rc=$f buggy_rc=$b"
[ $f -eq 0 ] && [ $b -ne 0 ]
