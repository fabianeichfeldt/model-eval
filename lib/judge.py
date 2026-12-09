"""Absolute, blind, single-run judging with Opus. The judge never sees the model id."""
import hashlib
import json
import os
import subprocess
import tempfile
import filecmp

from common import iter_files, read_text

JUDGE_MODEL = os.environ.get("EVAL_JUDGE_MODEL", "opus")
CRITERIA = ["correctness", "completeness", "faithfulness", "instruction_following", "craft"]

RUBRIC = """You have no tools; everything you need is below. Answer immediately with JSON only.
You are a strict senior reviewer rating ONE AI coding agent's work on ONE small delegated task.
Judge the work in absolute terms (not relative to other agents): a score of 3 is acceptable work a
busy developer would accept after small fixes, 5 is work they would accept as-is.

Score 1-5 (integers) on:
- correctness: is the result right? (facts, code behaviour, answer matches the reference)
- completeness: did it do everything the task asked?
- faithfulness: no invented facts, no claims unsupported by the inputs or by what the agent actually did
  (e.g. claiming tests pass when they do not)
- instruction_following: format, file names, constraints, files it was told not to touch
- craft: quality a senior developer/editor would accept as-is (idiomatic code, sensible tests, clear prose)

Use the reference notes to know what a great answer contains; the agent need not match them word for word.
Reply with ONLY a JSON object, no prose around it:
{"correctness":n,"completeness":n,"faithfulness":n,"instruction_following":n,"craft":n,"reason":"one sentence"}"""

PROMPT_FORMAT_VERSION = "1"  # bump when build_prompt() changes shape


def rubric_version():
    h = hashlib.sha256((RUBRIC + "|" + PROMPT_FORMAT_VERSION + "|" + JUDGE_MODEL).encode()).hexdigest()[:8]
    return f"{JUDGE_MODEL}/{h}"


def _section(title, body):
    return f"=== {title} ===\n{body}\n"


def workspace_inputs(task_dir, per_file=2500, total=20000):
    ws = os.path.join(task_dir, "workspace")
    chunks, used, omitted = [], 0, []
    for rel, p in iter_files(ws):
        txt = read_text(p)
        if txt is None:
            continue
        piece = f"--- {rel} ---\n{txt[:per_file]}" + ("\n[truncated]" if len(txt) > per_file else "")
        if used + len(piece) > total:
            omitted.append(rel)
            continue
        chunks.append(piece)
        used += len(piece)
    if omitted:
        chunks.append("(files omitted for length: " + ", ".join(omitted) + ")")
    return "\n\n".join(chunks) or "(workspace is empty)"


def changed_files(task_dir, run_ws, per_file=12000, total=40000):
    tmpl = os.path.join(task_dir, "workspace")
    chunks, used, deleted = [], 0, []
    seen = set()
    for rel, p in iter_files(run_ws):
        seen.add(rel)
        t = os.path.join(tmpl, rel)
        if os.path.exists(t) and filecmp.cmp(t, p, shallow=False):
            continue
        txt = read_text(p)
        if txt is None:
            continue
        piece = (f"--- FILE {rel} ({'modified' if os.path.exists(t) else 'new'}) ---\n"
                 f"{txt[:per_file]}" + ("\n[truncated]" if len(txt) > per_file else ""))
        if used + len(piece) > total:
            chunks.append(f"--- FILE {rel}: omitted for length ---")
            continue
        chunks.append(piece)
        used += len(piece)
    for rel, _ in iter_files(tmpl):
        if rel not in seen:
            deleted.append(rel)
    if deleted:
        chunks.append("DELETED FILES: " + ", ".join(deleted))
    return "\n\n".join(chunks) or "(no files created or changed)"


def build_prompt(task_dir, run_ws, reply, auto):
    prompt = read_text(os.path.join(task_dir, "prompt.txt")).strip()
    ref = read_text(os.path.join(task_dir, "reference.md")) or "(none)"
    check = f"passed={auto.get('passed')} score={auto.get('score')} :: {auto.get('notes', '')}"
    return "\n".join([
        RUBRIC, "",
        _section("TASK PROMPT GIVEN TO THE AGENT", prompt),
        _section("WORKSPACE INPUT FILES (before the agent started; may be truncated)", workspace_inputs(task_dir)),
        _section("REFERENCE NOTES (what a great answer contains)", ref),
        _section("AUTOMATIC CHECK RESULT", check),
        _section("AGENT FINAL REPLY", (reply or "(no reply)")[:4000]),
        _section("FILES CREATED/CHANGED BY THE AGENT", changed_files(task_dir, run_ws)),
    ])


def _parse(result_text):
    v = json.loads(result_text[result_text.index("{"): result_text.rindex("}") + 1])
    crit = {}
    for c in CRITERIA:
        n = int(v[c])
        if not 1 <= n <= 5:
            raise ValueError(f"{c}={n} out of range")
        crit[c] = n
    crit["reason"] = str(v.get("reason", ""))[:400]
    return crit


def judge_run(task_dir, run_ws, reply, auto, timeout=600):
    """Return dict(criteria..., mean, judge_cost_usd, judge_models) or dict(error=...)."""
    text = build_prompt(task_dir, run_ws, reply, auto)
    cmd = ["claude", "-p", "--model", JUDGE_MODEL, "--tools", "", "--setting-sources", "project",
           "--strict-mcp-config", "--no-session-persistence", "--output-format", "json"]
    err = ""
    for _ in range(2):  # one retry on malformed output
        with tempfile.TemporaryDirectory() as cwd:
            try:
                p = subprocess.run(cmd, input=text, capture_output=True, text=True, timeout=timeout, cwd=cwd)
            except subprocess.TimeoutExpired:
                err = "judge timeout"
                continue
        try:
            j = json.loads(p.stdout)
            crit = _parse(j.get("result", ""))
            crit["mean"] = round(sum(crit[c] for c in CRITERIA) / len(CRITERIA), 3)
            crit["judge_cost_usd"] = j.get("total_cost_usd")
            crit["judge_models"] = sorted((j.get("modelUsage") or {}).keys())
            return crit
        except Exception as e:
            err = f"{e}: {p.stdout[-300:]} {p.stderr[-200:]}"
    return dict(error=err[:600])


# v1: 0.4 auto + 0.6 judge (suite v1: auto checks were mostly pass/fail or shape-only).
# v2: 0.6 auto + 0.4 judge (suite v2: every auto check is graded 0..1 against hidden ground truth, so it is the
#     more objective signal; the judge still covers craft and faithfulness the checker cannot see).
SCORE_FORMULA = "v2"
AUTO_WEIGHT = 0.6


def run_score(auto_score, judge_mean):
    """Absolute run score 0-100: 60% automatic check, 40% judge (mean 1..5 mapped to 0..1)."""
    return round(100 * (AUTO_WEIGHT * auto_score + (1 - AUTO_WEIGHT) * (judge_mean - 1) / 4), 2)
