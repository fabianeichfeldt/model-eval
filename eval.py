#!/usr/bin/env python3
"""model-eval CLI.  Run with:  python3 -I eval.py <command> ...

  run         --model ID [--tasks 1,2] [--runs 2] [--timeout 900]
  judge       --model ID [--latest | --run TIMESTAMP] [--force]
  leaderboard [--any-version]
"""
import argparse
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "lib"))

import checks  # noqa: E402
import harnesses  # noqa: E402
import judge as judge_mod  # noqa: E402
import report  # noqa: E402
from common import RESULTS_DIR, SUITE_VERSION, get_model, iter_files, list_tasks, read_text, task_hash  # noqa: E402


def _tool_version(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=20).stdout.strip().splitlines()[0]
    except Exception:
        return None


def cmd_run(a):
    cfg = get_model(a.model)
    if cfg["harness"] not in harnesses.HARNESSES:
        raise SystemExit(f"unknown harness '{cfg['harness']}'. Known: {', '.join(harnesses.HARNESSES)}")
    run_fn = harnesses.HARNESSES[cfg["harness"]]
    want = set(a.tasks.split(",")) if a.tasks else None
    tasks = list_tasks(want)
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    batch = os.path.join(RESULTS_DIR, cfg["id"], ts)
    os.makedirs(batch)
    public_cfg = {k: v for k, v in cfg.items() if k != "env"}
    public_cfg["env_keys"] = sorted(cfg.get("env", {}))
    doc = dict(model=public_cfg, started=ts, suite_version=SUITE_VERSION, harness_version=_tool_version(
        ["claude", "--version"] if cfg["harness"] == "claude-code" else ["pi", "--version"]), runs=[])
    print(f"results: results/{cfg['id']}/{ts}")
    for num, name, tdir in tasks:
        prompt = read_text(os.path.join(tdir, "prompt.txt")).strip()
        thash = task_hash(tdir)  # taken before the runs; a fixture edited mid-run is detected below
        for n in range(1, a.runs + 1):  # strictly sequential
            if cfg.get("warmup_ollama_model"):
                harnesses.warm_ollama(cfg["warmup_ollama_model"])
            # Run outside the repo so the agent cannot see eval files or inherit repo-level instructions.
            with tempfile.TemporaryDirectory(prefix="model-eval-") as tmp:
                ws = os.path.join(tmp, "ws")
                src = os.path.join(tdir, "workspace")
                if os.path.isdir(src):
                    shutil.copytree(src, ws)
                else:
                    os.makedirs(ws)
                res = run_fn(cfg, prompt, ws, a.timeout)
                if res["meta"].get("api_error") and not res["meta"].get("models_used"):
                    # Usage limit, auth or API outage: not the model's fault. Do not record it as a failed run.
                    print(f"  {name} run {n}: ABORT infrastructure error ({res['meta']['api_error']}): "
                          f"{res['reply'][:120]}", flush=True)
                    return 3
                auto = checks.run_check(tdir, ws)
                out = os.path.join(batch, "outputs", name, f"run-{n}")
                os.makedirs(out)
                shutil.copytree(ws, os.path.join(out, "ws"), ignore=shutil.ignore_patterns("node_modules", ".git"))
            with open(os.path.join(out, "log.txt"), "w", encoding="utf-8") as f:
                f.write(res["raw"])
            with open(os.path.join(out, "reply.txt"), "w", encoding="utf-8") as f:
                f.write(res["reply"])
            if task_hash(tdir) != thash:
                print(f"  {name} run {n}: ABORT task fixtures changed during the run", flush=True)
                return 3
            rec = dict(task=name, run=n, task_hash=thash, wall_s=round(res["wall_s"], 1),
                       exit_code=res["exit_code"], timed_out=res["timed_out"], auto=auto, meta=res["meta"])
            doc["runs"].append(rec)
            with open(os.path.join(batch, "runs.json"), "w", encoding="utf-8") as f:
                json.dump(doc, f, indent=1)
            print(f"  {name} run {n}: {'PASS' if auto['passed'] else 'FAIL'} auto={auto['score']} "
                  f"wall={rec['wall_s']}s cost={res['meta'].get('cost_usd')} "
                  f"models={res['meta'].get('models_used')} {auto['notes'][:80]}", flush=True)
    return 0


def _latest(model_id):
    mdir = os.path.join(RESULTS_DIR, model_id)
    batches = sorted(d for d in os.listdir(mdir)) if os.path.isdir(mdir) else []
    if not batches:
        raise SystemExit(f"no runs for {model_id}; run `eval.py run --model {model_id}` first")
    return batches[-1]


def cmd_judge(a):
    get_model(a.model)
    ts = a.run or _latest(a.model)
    batch = os.path.join(RESULTS_DIR, a.model, ts)
    doc = json.load(open(os.path.join(batch, "runs.json"), encoding="utf-8"))
    spath = os.path.join(batch, "scores.json")
    prev = json.load(open(spath, encoding="utf-8")) if os.path.exists(spath) else dict(scores=[])
    rubric = judge_mod.rubric_version()
    done = {(s["task"], s["run"]): s for s in prev["scores"] if s.get("rubric") == rubric and "run_score" in s}
    tasks = {name: tdir for _, name, tdir in list_tasks()}
    out = dict(judge_model=judge_mod.JUDGE_MODEL, rubric=rubric, score_formula=judge_mod.SCORE_FORMULA,
               run_set=ts, scores=[])
    print(f"judging results/{a.model}/{ts} with {rubric}")
    cur = {name: task_hash(tdir) for name, tdir in tasks.items()}
    for r in doc["runs"]:
        key = (r["task"], r["run"])
        if r.get("task_hash") != cur.get(r["task"]) and not a.force:
            print(f"  {r['task']} run {r['run']}: skipped (made with older task fixtures; the leaderboard excludes it)")
            continue
        if key in done and not a.force:
            c = done[key]  # judge verdict is reused; the run score follows the current formula
            c["run_score"], c["formula"] = judge_mod.run_score(c["auto"], c["judge"]["mean"]), judge_mod.SCORE_FORMULA
            out["scores"].append(c)
            print(f"  {r['task']} run {r['run']}: cached {done[key]['run_score']}")
            continue
        rdir = os.path.join(batch, "outputs", r["task"], f"run-{r['run']}")
        if not os.path.isdir(rdir):
            raise SystemExit(f"missing outputs {rdir} (outputs are gitignored; re-run to judge)")
        reply = read_text(os.path.join(rdir, "reply.txt")) or ""
        j = judge_mod.judge_run(tasks[r["task"]], os.path.join(rdir, "ws"), reply, r["auto"])
        s = dict(task=r["task"], run=r["run"], rubric=rubric, formula=judge_mod.SCORE_FORMULA,
                 auto=r["auto"]["score"], judge=j)
        if "error" not in j:
            s["run_score"] = judge_mod.run_score(r["auto"]["score"], j["mean"])
            print(f"  {r['task']} run {r['run']}: judge mean {j['mean']} -> score {s['run_score']}  ({j['reason'][:70]})")
        else:
            print(f"  {r['task']} run {r['run']}: JUDGE ERROR {j['error'][:100]}")
        out["scores"].append(s)
        json.dump(out, open(spath, "w", encoding="utf-8"), indent=1)
    json.dump(out, open(spath, "w", encoding="utf-8"), indent=1)
    return 0


def cmd_leaderboard(a):
    print(report.write(a.any_version))
    return 0


def main():
    ap = argparse.ArgumentParser(prog="eval.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("run")
    p.add_argument("--model", required=True)
    p.add_argument("--tasks", default="", help="comma separated task numbers, default all")
    p.add_argument("--runs", type=int, default=2)
    p.add_argument("--timeout", type=int, default=900, help="seconds per run")
    p.set_defaults(fn=cmd_run)
    p = sub.add_parser("judge")
    p.add_argument("--model", required=True)
    p.add_argument("--latest", action="store_true", help="judge the newest run set (default)")
    p.add_argument("--run", help="run-set timestamp to judge instead of the latest")
    p.add_argument("--force", action="store_true", help="re-judge runs that already have a score")
    p.set_defaults(fn=cmd_judge)
    p = sub.add_parser("leaderboard")
    p.add_argument("--any-version", action="store_true", help="include runs from older tasks/judge versions")
    p.set_defaults(fn=cmd_leaderboard)
    a = ap.parse_args()
    sys.exit(a.fn(a))


if __name__ == "__main__":
    main()
