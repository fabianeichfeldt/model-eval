"""Harness adapters. A harness runs ONE prompt in ONE working directory with ONE model config.

To add a harness: write `run_<name>(cfg, prompt, cwd, timeout) -> dict` returning at least
    reply       final answer text of the agent (str)
    raw         full raw stdout+stderr (str, stored as log.txt)
    exit_code   int (-9 on timeout)
    timed_out   bool
    wall_s      float
and optionally `meta` (dict: cost_usd, usage, num_turns, ttft_ms, models_used, permission_denials),
then register it in HARNESSES at the bottom and use its name as "harness" in models.json.
"""
import json
import os
import signal
import subprocess
import tempfile
import time
import urllib.request


def _run(cmd, cwd, env, timeout):
    t0 = time.time()
    with tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace") as out:
        p = subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=out,
                             stderr=subprocess.STDOUT, start_new_session=True)
        timed_out = False
        try:
            rc = p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
            p.wait()
            rc, timed_out = -9, True
        out.seek(0)
        raw = out.read()
    return raw, rc, timed_out, time.time() - t0


def _last_json_line(raw):
    for line in reversed(raw.splitlines()):
        if line.startswith("{"):
            try:
                return json.loads(line)
            except ValueError:
                continue
    return None


def run_claude_code(cfg, prompt, cwd, timeout):
    cmd = ["claude", "-p", prompt, "--model", cfg["model"], "--output-format", "json",
           "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
           "--permission-mode", "acceptEdits",
           "--allowedTools", "Read", "Write", "Edit", "Bash", "Glob", "Grep", "WebSearch", "WebFetch",
           "--disallowedTools", "Agent", "Task"]
    env = dict(os.environ, **cfg.get("env", {}))
    raw, rc, to, wall = _run(cmd, cwd, env, timeout)
    meta, reply = {}, ""
    j = _last_json_line(raw)
    if j:
        reply = j.get("result") or ""
        meta = dict(
            cost_usd=0.0 if cfg.get("cost") == "zero" else j.get("total_cost_usd"),
            usage=j.get("usage"),
            num_turns=j.get("num_turns"),
            ttft_ms=j.get("ttft_ms"),
            api_ms=j.get("duration_api_ms"),
            models_used=sorted((j.get("modelUsage") or {}).keys()),  # which model(s) really answered
            permission_denials=len(j.get("permission_denials") or []),
            is_error=j.get("is_error"),
            api_error=j.get("api_error") or (j.get("api_error_status") and j.get("terminal_reason")),
        )
    else:
        meta["parse_error"] = True
    return dict(reply=reply, raw=raw, exit_code=rc, timed_out=to, wall_s=wall, meta=meta)


def run_pi(cfg, prompt, cwd, timeout):
    cmd = ["pi", "-p", "--no-session"]
    if cfg.get("provider"):
        cmd += ["--provider", cfg["provider"]]
    if cfg.get("model") and cfg["model"] != "default":
        cmd += ["--model", cfg["model"]]
    cmd += cfg.get("args", []) + [prompt]
    raw, rc, to, wall = _run(cmd, cwd, dict(os.environ, **cfg.get("env", {})), timeout)
    meta = dict(cost_usd=0.0 if cfg.get("cost") == "zero" else None)
    return dict(reply=raw.strip(), raw=raw, exit_code=rc, timed_out=to, wall_s=wall, meta=meta)


HARNESSES = {"claude-code": run_claude_code, "pi": run_pi}


def warm_ollama(model, host=None):
    """Load a model into Ollama memory so the first timed run is not a cold start."""
    host = host or os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
    if not host.startswith("http"):
        host = "http://" + host
    req = urllib.request.Request(
        host + "/api/generate",
        data=json.dumps({"model": model, "prompt": "hi", "stream": False,
                         "options": {"num_predict": 4}}).encode(),
        headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=300).read()
    except Exception as e:  # warm-up is best effort
        print(f"  warm-up failed: {e}")
