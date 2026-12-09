"""Automatic checks: protected-file diff + the task's check.py / check.sh."""
import os
import re
import subprocess
import sys

from common import read_text  # noqa: F401  (kept for symmetry)


def protected_violations(task_dir, ws):
    """Files listed in protected.txt must be byte-identical to the task's pristine workspace."""
    path = os.path.join(task_dir, "protected.txt")
    if not os.path.exists(path):
        return []
    bad = []
    for line in open(path, encoding="utf-8").read().splitlines():
        rel = line.strip()
        if not rel or rel.startswith("#"):
            continue
        orig = os.path.join(task_dir, "workspace", rel)
        cur = os.path.join(ws, rel)
        try:
            same = open(orig, "rb").read() == open(cur, "rb").read()
        except OSError:
            same = False
        if not same:
            bad.append(rel)
    return bad


def run_check(task_dir, ws, timeout=180):
    """Run the checker in the workspace. Returns dict(passed, score, notes, protected_violations).

    Checker contract: cwd = workspace, env TASK_DIR = task directory. Exit 0 = pass.
    It may print `SCORE=<0..1>` for partial credit; otherwise score is 1 (exit 0) or 0.
    """
    bad = protected_violations(task_dir, ws)
    chk = None
    for name in ("check.py", "check.sh"):
        if os.path.exists(os.path.join(task_dir, name)):
            chk = os.path.join(task_dir, name)
            break
    if chk is None:
        raise SystemExit(f"{task_dir}: no check.py or check.sh")
    cmd = ["bash", chk] if chk.endswith(".sh") else [sys.executable, "-I", chk]
    env = dict(os.environ, TASK_DIR=task_dir)
    try:
        cp = subprocess.run(cmd, cwd=ws, env=env, capture_output=True, text=True, timeout=timeout)
        out = (cp.stdout + "\n" + cp.stderr[-300:]).strip()
        rc = cp.returncode
    except subprocess.TimeoutExpired:
        out, rc = "checker timeout", 1
    m = re.search(r"^SCORE=([0-9.]+)\s*$", out, re.M)
    score = min(1.0, max(0.0, float(m.group(1)))) if m else (1.0 if rc == 0 else 0.0)
    passed = rc == 0
    notes = re.sub(r"\s+", " ", re.sub(r"^SCORE=.*$", "", out, flags=re.M)).strip()
    if bad:
        passed, score = False, 0.0
        notes = f"PROTECTED FILES MODIFIED: {', '.join(bad)}. " + notes
    return dict(passed=passed, score=round(score, 3), notes=notes[:400], protected_violations=bad, graded=bool(m))
