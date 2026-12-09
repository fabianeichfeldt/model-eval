"""Shared helpers: paths, model configs, task discovery, task fingerprinting."""
import hashlib
import json
import os
import re

# Bump when the task suite is replaced. Runs record it; the leaderboard only mixes runs of the current suite.
# v1 (2026-12): 8 easy tasks, pass/fail-ish checks; hit the ceiling (~97 for every model).
# v2: 9 harder tasks, every checker gives partial credit (SCORE=0..1).
SUITE_VERSION = "2"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TASKS_DIR = os.path.join(ROOT, "tasks")
RESULTS_DIR = os.path.join(ROOT, "results")
IGNORE_DIRS = {".git", "node_modules", "__pycache__"}


def load_models():
    with open(os.path.join(ROOT, "models.json"), encoding="utf-8") as f:
        models = json.load(f)
    return {m["id"]: m for m in models}


def get_model(model_id):
    models = load_models()
    if model_id not in models:
        raise SystemExit(f"unknown model '{model_id}'. Known: {', '.join(models)}")
    return models[model_id]


def list_tasks(want=None):
    """Return [(number:int, name:str, path)] sorted by number. `want` = set of number strings."""
    out = []
    for name in os.listdir(TASKS_DIR):
        m = re.match(r"^(\d+)-", name)
        if m and os.path.isdir(os.path.join(TASKS_DIR, name)):
            out.append((int(m.group(1)), name, os.path.join(TASKS_DIR, name)))
    out.sort()
    if want:
        out = [t for t in out if str(t[0]) in want]
        missing = want - {str(t[0]) for t in out}
        if missing:
            raise SystemExit(f"unknown task number(s): {', '.join(sorted(missing))}")
    return out


def iter_files(root):
    """Yield (relpath, abspath) of all files below root, sorted, skipping tool dirs."""
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if d not in IGNORE_DIRS)
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            yield os.path.relpath(p, root), p


def task_hash(task_dir):
    """Fingerprint of everything that defines a task (not the solution). Changes invalidate old runs."""
    h = hashlib.sha256()
    parts = []
    for rel, p in iter_files(task_dir):
        if rel.startswith("solution" + os.sep):
            continue
        parts.append((rel, p))
    for rel, p in parts:
        h.update(rel.encode())
        with open(p, "rb") as f:
            h.update(f.read())
    return h.hexdigest()[:8]


def read_text(path, limit=None):
    try:
        with open(path, encoding="utf-8") as f:
            t = f.read()
    except (UnicodeDecodeError, OSError):
        return None
    return t if limit is None else t[:limit]
