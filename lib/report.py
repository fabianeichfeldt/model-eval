"""Leaderboard: aggregates committed runs.json + scores.json files into LEADERBOARD.md."""
import json
import os
import statistics

from common import RESULTS_DIR, ROOT, SUITE_VERSION, list_tasks, load_models, task_hash
from judge import SCORE_FORMULA, rubric_version, run_score


def _load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def collect(any_version=False):
    """Return {model_id: {"scored": [...], "stale": int, "old_suite": int, "judges": set}}.

    Runs of another suite version are never mixed in (not even with --any-version); runs of the current suite
    with older task fixtures or another judge version are excluded unless any_version is set.
    Run scores are recomputed from the stored auto score and judge mean with the current formula."""
    cur_rubric = rubric_version()
    cur_tasks = {name: task_hash(p) for _, name, p in list_tasks()}
    data = {}
    if not os.path.isdir(RESULTS_DIR):
        return data
    for mid in sorted(os.listdir(RESULTS_DIR)):
        mdir = os.path.join(RESULTS_DIR, mid)
        for ts in sorted(os.listdir(mdir)) if os.path.isdir(mdir) else []:
            runs = _load(os.path.join(mdir, ts, "runs.json"))
            scores = _load(os.path.join(mdir, ts, "scores.json"))
            if not runs or not scores:
                continue
            by_key = {(r["task"], r["run"]): r for r in runs["runs"]}
            entry = data.setdefault(mid, dict(scored=[], stale=0, old_suite=0, judges=set()))
            if runs.get("suite_version", "1") != SUITE_VERSION:
                entry["old_suite"] += sum(1 for s in scores["scores"] if "run_score" in s)
                continue
            for s in scores["scores"]:
                r = by_key.get((s["task"], s["run"]))
                if r is None or "run_score" not in s:
                    continue
                ok_task = r.get("task_hash") == cur_tasks.get(s["task"])
                ok_judge = s.get("rubric") == cur_rubric
                if not any_version and not (ok_task and ok_judge):
                    entry["stale"] += 1
                    continue
                entry["judges"].add(s.get("rubric"))
                entry["scored"].append(dict(task=s["task"], run_score=run_score(s["auto"], s["judge"]["mean"]), passed=r["auto"]["passed"],
                                            wall_s=r["wall_s"], cost=(r.get("meta") or {}).get("cost_usd"),
                                            cost_mode=runs["model"].get("cost"), comparable=ok_task and ok_judge))
    return data


def build(any_version=False):
    data = collect(any_version)
    tasks = list_tasks()
    models = load_models()
    rows = []
    for mid, e in data.items():
        sc = e["scored"]
        if not sc:
            continue
        per_task = {}
        for n, name, _ in tasks:
            v = [x["run_score"] for x in sc if x["task"] == name]
            if v:
                per_task[n] = statistics.mean(v)
        rating = statistics.mean(per_task.values())
        costs = [x["cost"] for x in sc if x["cost"] is not None]
        rows.append(dict(
            id=mid, rating=rating, ntasks=len(per_task), runs=len(sc),
            pass_rate=sum(x["passed"] for x in sc) / len(sc),
            wall=statistics.median(x["wall_s"] for x in sc),
            cost=(statistics.mean(costs) if costs else None), per_task=per_task,
            judges=sorted(j for j in e["judges"] if j), stale=e["stale"],
            all_comparable=all(x["comparable"] for x in sc)))
    rows.sort(key=lambda r: -r["rating"])
    cur = rubric_version()
    L = ["# Leaderboard", "",
         f"**Task suite v{SUITE_VERSION}**, score formula {SCORE_FORMULA}. "
         "Absolute rating 0-100 per model: mean over tasks of the mean run score "
         "(run score = 100 x (0.6 x auto check + 0.4 x (judge mean - 1) / 4)). "
         "Each task has equal weight. See README for the method and caveats.", "",
         f"Current judge/rubric version: `{cur}`. Only runs made with current task fixtures and this judge version "
         "are listed unless the leaderboard is built with `--any-version`.", ""]
    head = ["#", "Model", "Rating", "Tasks", "Runs", "Pass rate", "Median wall s", "Cost / task (USD)"]
    head += [f"T{n}" for n, _, _ in tasks] + ["Judge"]
    L.append("| " + " | ".join(head) + " |")
    L.append("|" + "|".join(["---"] * len(head)) + "|")
    for i, r in enumerate(rows, 1):
        partial = r["ntasks"] < len(tasks)
        cost = "n/a" if r["cost"] is None else f"{r['cost']:.4f}"
        cells = [str(i), f"`{r['id']}`", f"**{r['rating']:.1f}**" + ("\\*" if partial else ""),
                 f"{r['ntasks']}/{len(tasks)}", str(r["runs"]), f"{100 * r['pass_rate']:.0f}%",
                 f"{r['wall']:.0f}", cost]
        cells += [f"{r['per_task'][n]:.0f}" if n in r["per_task"] else "-" for n, _, _ in tasks]
        jd = ", ".join(r["judges"])
        cells.append(jd + ("" if r["all_comparable"] else " (NOT COMPARABLE)"))
        L.append("| " + " | ".join(cells) + " |")
    if not rows:
        L.append("| | _no scored runs yet_ |" + " |" * (len(head) - 2))
    L += ["", "\\* rating covers only the tasks listed under Tasks; compare full-coverage models only.", ""]
    if len({j for r in rows for j in r["judges"]}) > 1:
        L += ["> WARNING: scores come from different judge versions and are not directly comparable.", ""]
    stale = [f"`{r['id']}` ({r['stale']} runs)" for r in rows if r["stale"]]
    stale += [f"`{m}` ({e['stale']} runs)" for m, e in data.items() if e["stale"] and not e["scored"]]
    if stale:
        L += ["Excluded as made with older task fixtures or another judge version: " + ", ".join(stale), ""]
    old = [f"`{m}` ({e['old_suite']} runs)" for m, e in data.items() if e["old_suite"]]
    if old:
        L += [f"Not shown: runs of older task suites (v1 hit the ceiling at ~97 for every model and is not comparable "
              f"with v{SUITE_VERSION}; its results stay in `results/` as history): " + ", ".join(old), ""]
    L += ["Tasks: " + "; ".join(f"T{n} = {name.split('-', 1)[1]}" for n, name, _ in tasks), ""]
    L += ["Cost: Claude Code `total_cost_usd` for models with `cost: reported`; 0 for local models "
          "(`cost: zero`); `n/a` when the harness reports no cost."]
    known = set(models)
    unknown = [r["id"] for r in rows if r["id"] not in known]
    if unknown:
        L += ["", "Note: not in models.json any more: " + ", ".join(unknown)]
    return "\n".join(L) + "\n"


def write(any_version=False):
    text = build(any_version)
    with open(os.path.join(ROOT, "LEADERBOARD.md"), "w", encoding="utf-8") as f:
        f.write(text)
    return text
