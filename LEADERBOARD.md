# Leaderboard

**Task suite v2**, score formula v2. Absolute rating 0-100 per model: mean over tasks of the mean run score (run score = 100 x (0.6 x auto check + 0.4 x (judge mean - 1) / 4)). Each task has equal weight. See README for the method and caveats.

Current judge/rubric version: `opus/fc13f3e4`. Only runs made with current task fixtures and this judge version are listed unless the leaderboard is built with `--any-version`.

| # | Model | Rating | Tasks | Runs | Pass rate | Median wall s | Cost / task (USD) | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | Judge |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `sonnet@claude-code` | **98.8** | 9/9 | 18 | 100% | 20 | 0.1515 | 98 | 100 | 100 | 98 | 97 | 98 | 98 | 100 | 100 | opus/fc13f3e4 |
| 2 | `haiku@claude-code` | **95.5** | 9/9 | 18 | 100% | 44 | 0.0319 | 93 | 98 | 95 | 98 | 90 | 96 | 99 | 100 | 90 | opus/fc13f3e4 |
| 3 | `qwen4-35b-nvfp4@pi` | **90.0** | 9/9 | 18 | 94% | 247 | 0.0000 | 98 | 100 | 99 | 41 | 85 | 99 | 99 | 100 | 89 | opus/fc13f3e4 |
| 4 | `qwen4-35b-nvfp4@claude-code` | **69.1** | 9/9 | 18 | 72% | 780 | 0.0000 | 100 | 50 | 95 | 4 | 4 | 85 | 99 | 98 | 87 | opus/fc13f3e4 |
| 5 | `gemma4-31b@pi` | **41.6** | 9/9 | 18 | 39% | 900 | 0.0000 | 2 | 4 | 88 | 16 | 4 | 91 | 51 | 58 | 60 | opus/fc13f3e4 |

\* rating covers only the tasks listed under Tasks; compare full-coverage models only.

Not shown: runs of older task suites (v1 hit the ceiling at ~97 for every model and is not comparable with v2; its results stay in `results/` as history): `haiku@claude-code` (17 runs), `qwen4-35b-nvfp4@claude-code` (16 runs), `qwen4-35b-nvfp4@pi` (16 runs)

Tasks: T1 = summary; T2 = extraction; T3 = copyreview; T4 = port; T5 = tests; T6 = plan; T7 = web; T8 = repo; T9 = debug

Cost: Claude Code `total_cost_usd` for models with `cost: reported`; 0 for local models (`cost: zero`); `n/a` when the harness reports no cost.
