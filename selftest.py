#!/usr/bin/env python3
"""Checks every task: the reference solution must pass its checker, the untouched workspace must not,
and protected files must be enforced. Run:  python3 -I selftest.py   (task 7 needs an authenticated `gh`)."""
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib"))
import checks  # noqa: E402
from common import list_tasks  # noqa: E402


def fresh_ws(tdir, tmp):
    ws = os.path.join(tmp, "ws")
    src = os.path.join(tdir, "workspace")
    shutil.copytree(src, ws) if os.path.isdir(src) else os.makedirs(ws)
    return ws


def apply_solution(tdir, ws):
    sol = os.path.join(tdir, "solution")
    for dp, _, fns in os.walk(sol):
        for fn in fns:
            if fn == "solve.py":
                continue
            dst = os.path.join(ws, os.path.relpath(os.path.join(dp, fn), sol))
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy(os.path.join(dp, fn), dst)
    if os.path.exists(os.path.join(sol, "solve.py")):
        subprocess.run([sys.executable, "-I", os.path.join(sol, "solve.py")], cwd=ws, check=True)


def main():
    failures = 0
    for num, name, tdir in list_tasks():
        problems = []
        for f in ("prompt.txt", "reference.md"):
            if not os.path.exists(os.path.join(tdir, f)):
                problems.append(f"missing {f}")
        with tempfile.TemporaryDirectory() as tmp:
            ws = fresh_ws(tdir, tmp)
            apply_solution(tdir, ws)
            r = checks.run_check(tdir, ws)
            if not r["passed"] or r["score"] < 1:
                problems.append(f"solution does not pass: {r}")
        with tempfile.TemporaryDirectory() as tmp:
            ws = fresh_ws(tdir, tmp)
            r = checks.run_check(tdir, ws)
            if r["passed"] or r["score"] >= 1:
                problems.append(f"untouched workspace passes: {r}")
        prot = os.path.join(tdir, "protected.txt")
        if os.path.exists(prot):
            with tempfile.TemporaryDirectory() as tmp:
                ws = fresh_ws(tdir, tmp)
                apply_solution(tdir, ws)
                target = open(prot).read().split()[0]
                with open(os.path.join(ws, target), "a") as f:
                    f.write("\n// tampered\n")
                r = checks.run_check(tdir, ws)
                if r["passed"] or not r["protected_violations"]:
                    problems.append(f"tampering with {target} not detected: {r}")
        print(f"{'FAIL' if problems else 'ok  '} {name}" + "".join(f"\n     {p}" for p in problems))
        failures += bool(problems)
    print("selftest:", "FAILED" if failures else "all tasks ok")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
