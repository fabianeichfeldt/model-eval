# model-eval

A small, reusable harness that rates coding agents and models on **small delegated tasks** and gives each one
an **absolute score from 0 to 100**. Scores are judged one run at a time, blind to the model, against a fixed
rubric, so a new model can be added later without re-judging the old ones.

The question it answers: *is model X good enough for small delegated tasks* (for example as a cheaper or local
replacement for a hosted model like Haiku)?

**Task suite v2** (`SUITE_VERSION` in `lib/common.py`). Suite v1 (8 easy tasks) hit the ceiling: Haiku and Qwen4-35B-A3B
in pi and in Claude Code all scored 97-98, so it could not separate models. v2 replaces every task with a harder one that
gives partial credit. v1 results stay in `results/` as history but are never mixed into the v2 leaderboard.

Python 3 standard library only. Needs `claude` (Claude Code CLI) for the judge and the `claude-code` harness,
Node 24 (runs `.ts` files natively), and an authenticated `gh` for task 7. `pi` is only needed for `pi` models.

## Quick start

```sh
python3 -I selftest.py                                   # every checker passes its reference solution
python3 -I eval.py run --model haiku@claude-code --runs 2        # all 9 tasks, sequential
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
  check.py | check.sh    automatic check; cwd = run workspace, env TASK_DIR = task dir; prints SCORE=<0..1>
                         (required, partial credit); exit 0 = pass (SCORE >= 0.8)
  reference.md           what a great answer contains (read by the judge only)
  hidden/                optional files the agent never sees (used by the checker)
  protected.txt          optional: files the agent must not modify (diffed by the runner)
  solution/              reference solution (selftest only; never visible to agents)
results/<model-id>/<timestamp>/
  runs.json, scores.json committed; outputs/ (workspaces, raw logs) gitignored
LEADERBOARD.md           generated
```

## Tasks (suite v2)

Every checker prints a graded `SCORE` (0..1); "pass" in the leaderboard means SCORE >= 0.8.

| # | Category | What | Auto check (SCORE) | What makes it hard |
|---|---|---|---|---|
| 1 | summary | ~17K-token project log of a fictional ferry cooperative -> 12-topic status brief (<= 15 bullets, <= 300 words) | required facts found (keyword groups) - 0.1 per superseded/rejected value stated; length penalties | entries out of file order (latest date wins), facts changed twice, one change reverted, distractor proposals and vendor quotes |
| 2 | extraction | 18 messy decision notes -> strict JSON (date, title, owner, tags, status, superseded_by) | correct fields / 108, x0.9 for wrong sort order | mixed date formats incl. DD/MM/YYYY, frontmatter vs filename conflicts, titles hidden behind fenced code / quotes, cross-note supersede and revert chains |
| 3 | copy review | 1,500-word draft, style guide with 10 AI-writing tell categories and exceptions | F1 over 12 planted tells; flagging one of 5 look-alike exempt traps is a false positive | subtle tells, traps that resemble tells but are exempt (literal triads, quoted speech, statistical "robust") |
| 4 | code port | 160-line C# billing module -> TypeScript | 36 hidden tests, pass fraction | `DateOnly.AddMonths` clamping, banker's vs away-from-zero rounding, integer division toward zero, `N2` formatting, ordinal sort, stable LINQ grouping |
| 5 | tests from spec | write a unittest suite for a version-range module from its spec | fraction of 20 hidden mutants killed; 0 if the suite fails on the correct code; `vrange.py` protected | subtle mutants (prerelease ordering, caret on 0.x / 0.0.x, prerelease rule, build metadata, whitespace, invalid ranges) |
| 6 | plan edit | 5-step plan on an 11-file Node project: refactor, data-format migration v1 -> v2, new rules, CLI, README | 27 hidden tests, pass fraction (x0.8 if visible tests fail); visible tests protected | pure migration with id assignment, next id = max + 1, error order, numeric loan-id sort, CLI must go through injected io |
| 7 | web | multi-hop: Latest releases of two GitHub repos, day difference, a 2025 release count, license of the older one | 7 facts, ground truth fetched live with `gh api` at check time | "Latest" vs pre-releases, pagination for the count, the license depends on the comparison |
| 8 | repo search | 130-file fictional repo: effective upload limit and retention for one deployment, source files, governing ADR | 5 fields, equal weight | precedence only in code (env var beats config files), outdated docs, decoy fixtures/backups, superseded/rejected/proposed ADRs, an accepted ADR that is not shipped yet |
| 9 | debug | two failing report tests; root causes in two other files (ISO week maths in local time, hours parsing) | 20 hidden regression tests, pass fraction (x0.8 if visible tests fail); test file protected | symptom in report.js, causes in dates.js and parse.js; 53-week years, DST, time zone west of UTC, decimal comma and h:mm |

All fixtures are self-written and fictional. Task 5 keeps the v1 lesson that a model may "fix" the code it was only supposed
to test: modifying a protected file sets the automatic score to 0.

## Scoring

Per run (judged alone):

```
auto  = checker SCORE (0..1); 0 if a protected file was modified
judge = mean of 5 criteria, each 1-5: correctness, completeness, faithfulness, instruction_following, craft
run score = 100 x (0.6 x auto + 0.4 x (judge - 1) / 4)          # formula v2
```

Formula v1 was `0.4 x auto + 0.6 x judge`, chosen when most auto checks were pass/fail or shape-only. In suite v2 every
auto check is graded against hidden ground truth, so it is the more objective signal and carries 60%; the judge still covers
what checkers cannot see (faithfulness of the reply, craft, a summary's wording). The leaderboard recomputes run scores from
the stored auto score and judge mean with the current formula (`SCORE_FORMULA` in `lib/judge.py`), so a formula change
needs no re-judging.

The judge (Opus via `claude -p --tools ""`) sees: the task prompt, the workspace input files (truncated), the
`reference.md`, the automatic check output, the agent's final reply and the files it created or changed. It never
sees the model id. Model **rating** = mean over tasks of the mean run score (each task has equal weight).

Every score records the judge model and a rubric version (`opus/<hash of rubric text + prompt format + judge model>`);
every run records a fingerprint of its task (prompt, workspace, checker, reference, hidden files) and the suite version.
The leaderboard only lists runs of the current suite version whose task fingerprint and rubric version match the current
repo; runs of older suites are never shown (not even with `--any-version`) and are counted in a note. Changing a task or
the rubric therefore invalidates old numbers instead of silently mixing them.

Leaderboard columns: rating, tasks covered, runs, pass rate (SCORE >= 0.8), median wall seconds, mean cost per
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
3. `python3 -I selftest.py` must pass: the solution scores >= 0.99, the untouched workspace <= 0.2, the checker prints `SCORE=`,
   tampering with a protected file is caught.
4. New or changed tasks change the fingerprint, so only new runs count on the leaderboard. Task weights are equal, so all models must be
   re-run to cover a new task.

Do not put private data into fixtures: this repo is meant to be public.

## Caveats

- **Small n.** 9 tasks x 2 runs per model. Treat differences of a few points as noise; run more `--runs` for close calls.
- **Calibration (2026-12-09, unfinished).** Sonnet 5.5 rates 98.8 and Haiku 5.5 rates 95.5 (see `LEADERBOARD.md`). Two hardening
  rounds (more traps, synthesis facts, more hidden tests and mutants) barely moved Haiku: on unambiguous, spec-driven tasks of
  delegated size it is close to Sonnet. The target (Haiku 50-85) is not met; v2 mainly spreads weaker models (long inputs, many
  hidden checks). Local models were not used for calibration, so the floor is untested.
- **Judge bias.** One LLM judge (Opus), 5 coarse criteria. It may favour its own style and verbose answers. Scores are comparable only under the same
  rubric version. Auto checks carry 60%; tasks 1 and 3 still check by keyword or quote matching, which a correct but unusually worded answer can miss.
- **Harness differences.** Results measure model plus harness. `pi` has no web tool, so task 7 is expected to fail there (an agent with Bash and an
  authenticated `gh` can still answer it). `WebSearch` is an Anthropic server-side tool and likely fails against an Ollama backend; `WebFetch` may still work.
  Tool prompts, permissions and turn limits differ between harnesses.
- **Local environment leaks.** `--setting-sources project` limits settings, but user-level instructions may still be loaded by Claude Code. Runs happen in a
  temporary directory outside this repo so repo files are never visible to the agent. Keep a clean profile for published numbers.
- **Live task.** Task 7's ground truth changes over time (fetched at check time; a release published in the last 24 h also accepts the previous one).
  Run it close to the agent run.
- **Timing** depends on the machine and on load; do not run other heavy jobs during a run.
- **Import.** Results from older, ad-hoc versions of this harness (pairwise judging, other rubrics, other fixtures) are not comparable and must not be
  copied into `results/`. Re-run instead.
