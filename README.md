# model-eval

A small, reusable harness that rates coding agents and models on **small delegated tasks** and gives each one
an **absolute score from 0 to 100**. Scores are judged one run at a time, blind to the model, against a fixed
rubric, so a new model can be added later without re-judging the old ones.

The question it answers: *is model X good enough for small delegated tasks* (for example as a cheaper or local
replacement for a hosted model like Haiku)?

Python 3 standard library only. Needs `claude` (Claude Code CLI) for the judge and the `claude-code` harness,
Node 24 (runs `.ts` files natively), and an authenticated `gh` for task 7. `pi` is only needed for `pi` models.

## Quick start

```sh
python3 -I selftest.py                                   # every checker passes its reference solution
python3 -I eval.py run --model haiku@claude-code --runs 2        # all 8 tasks, sequential
python3 -I eval.py judge --model haiku@claude-code --latest      # Opus scores each run -> scores.json
python3 -I eval.py leaderboard                                   # writes LEADERBOARD.md
```

Options: `run --tasks 1,2,6`, `--runs N` (default 2), `--timeout SECONDS` (default 900 per run).
Runs are always sequential (timings stay clean). `judge` skips runs already scored with the current rubric
(`--force` to redo, `--run <timestamp>` to pick a batch).

## Layout

```
models.json              model configs
eval.py                  CLI (run / judge / leaderboard)
selftest.py              verifies tasks against reference solutions
lib/                     harness adapters, checks, judge, leaderboard
tasks/<n>-<name>/
  prompt.txt             what the agent is told
  workspace/             starting files (copied to a temp dir outside this repo for each run)
  check.py | check.sh    automatic check; cwd = run workspace, env TASK_DIR = task dir; exit 0 = pass;
                         may print SCORE=<0..1> for partial credit
  reference.md           what a great answer contains (read by the judge only)
  hidden/                optional files the agent never sees (used by the checker)
  protected.txt          optional: files the agent must not modify (diffed by the runner)
  solution/              reference solution (selftest only; never visible to agents)
results/<model-id>/<timestamp>/
  runs.json, scores.json committed; outputs/ (workspaces, raw logs) gitignored
LEADERBOARD.md           generated
```

## Tasks

| # | Category | What | Auto check |
|---|---|---|---|
| 1 | summary | 5-bullet summary of a note (fictional bakery notes) | exactly 5 one-line bullets |
| 2 | extraction | dates and titles from 3 decision notes into JSON | exact JSON |
| 3 | copy review | find 6 planted AI-writing tells | SCORE = found / 6 (pass at 4) |
| 4 | code port | C# token bucket to TypeScript, `node --test` | tests pass, test file protected |
| 5 | tests from spec | write unittest suite; repo has a planted bug | suite passes on fixed impl and fails on buggy one; `splitter.py` protected |
| 6 | plan edit | execute a 3-step plan in JS | tests pass, test file protected |
| 7 | web search | latest Ollama release; ground truth fetched live via `gh api repos/ollama/ollama/releases/latest` | tag, date, URL |
| 8 | repo search | find the decision record with a date in a small fictional repo (decoys, a superseded record) | file and date |

All fixtures are self-written and fictional. Task 5 exists because a model once "fixed" the bug it was only
supposed to test, and the pure test-based check did not notice: modifying a protected file now fails the
automatic check.

## Scoring

Per run (judged alone):

```
auto  = checker result: 1 / 0, or SCORE (0..1); 0 if a protected file was modified
judge = mean of 5 criteria, each 1-5: correctness, completeness, faithfulness, instruction_following, craft
run score = 100 x (0.4 x auto + 0.6 x (judge - 1) / 4)
```

The judge (Opus via `claude -p --tools ""`) sees: the task prompt, the workspace input files (truncated), the
`reference.md`, the automatic check output, the agent's final reply and the files it created or changed. It never
sees the model id. Model **rating** = mean over tasks of the mean run score (each task has equal weight).

Every score records the judge model and a rubric version (`opus/<hash of rubric text + prompt format + judge model>`);
every run records a fingerprint of its task (prompt, workspace, checker, reference). The leaderboard only lists
runs whose task fingerprint and rubric version match the current repo, and flags anything else. Changing a task or
the rubric therefore invalidates old numbers instead of silently mixing them.

Leaderboard columns: rating, tasks covered, runs, pass rate (checker exit 0), median wall seconds, mean cost per
task, per-task mean score, judge version.

## Add a model

Append to `models.json`:

```json
{ "id": "name@harness", "harness": "claude-code", "model": "haiku", "cost": "reported" }
```

- `harness`: `claude-code` or `pi`. `model` is passed as `--model` (for `pi`, `"default"` means pi's configured default; optional `provider` and `args` are passed through).
- `env` (optional): environment for the process. To run Claude Code against a local Ollama server set
  `ANTHROPIC_BASE_URL=http://localhost:11434`, `ANTHROPIC_AUTH_TOKEN=ollama`, `ANTHROPIC_API_KEY=""`, and map every model slot
  (`ANTHROPIC_MODEL`, `ANTHROPIC_DEFAULT_{HAIKU,SONNET,OPUS}_MODEL`, `ANTHROPIC_SMALL_FAST_MODEL`, `CLAUDE_CODE_SUBAGENT_MODEL`) to the local
  model; see the example entry. Set `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`.
- `warmup_ollama_model` (optional): loaded into Ollama before each run so cold starts do not count (host from `OLLAMA_HOST`).
- `cost`: `reported` uses Claude Code's `total_cost_usd`; `zero` forces 0 for local models (Claude Code prints a bogus price for unknown models).
- Check `models_used` in `runs.json` (taken from Claude Code's `modelUsage`): it proves which model actually answered.

### Add a harness

Write `run_<name>(cfg, prompt, cwd, timeout)` in `lib/harnesses.py` returning `reply`, `raw`, `exit_code`, `timed_out`,
`wall_s` and optionally `meta` (`cost_usd`, `usage`, `num_turns`, `ttft_ms`, `models_used`), and register it in `HARNESSES`.

## Add a task

1. Create `tasks/<n>-<name>/` with `prompt.txt`, `workspace/`, `check.py` or `check.sh`, `reference.md`, `solution/`.
2. Optional `hidden/` and `protected.txt` (one relative path per line).
3. `python3 -I selftest.py` must pass: the solution passes, the untouched workspace does not, tampering with a protected file is caught.
4. New or changed tasks change the fingerprint, so only new runs count on the leaderboard. Task weights are equal, so all models must be
   re-run to cover a new task.

Do not put private data into fixtures: this repo is meant to be public.

## Caveats

- **Small n.** 8 tasks x 1-2 runs per model. Treat differences of a few points as noise; run more `--runs` for close calls.
- **Judge bias.** One LLM judge (Opus), 5 coarse criteria. It may favour its own style and verbose answers. Scores are comparable only under the same
  rubric version. Auto checks carry 40% to anchor the score in something objective, but tasks 1 and 3 check only shape or keywords.
- **Harness differences.** Results measure model plus harness. `pi` has no web tool, so task 7 is expected to fail there. `WebSearch` is an Anthropic
  server-side tool and likely fails against an Ollama backend; `WebFetch` may still work. Tool prompts, permissions and turn limits differ between harnesses.
- **Local environment leaks.** `--setting-sources project` limits settings, but user-level instructions may still be loaded by Claude Code. Runs happen in a
  temporary directory outside this repo so repo files are never visible to the agent. Keep a clean profile for published numbers.
- **Live tasks.** Task 7's ground truth changes over time (it is fetched at check time), so run it close to the time of the agent run.
- **Timing** depends on the machine and on load; do not run other heavy jobs during a run.
- **Import.** Results from older, ad-hoc versions of this harness (pairwise judging, other rubrics, other fixtures) are not comparable and must not be
  copied into `results/`. Re-run instead.
- The fixtures may be too easy for strong models (ceiling effect); add harder tasks rather than reweighting.
