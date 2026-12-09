# Leaderboard

Absolute rating 0-100 per model: mean over tasks of the mean run score (run score = 100 x (0.4 x auto check + 0.6 x (judge mean - 1) / 4)). Each task has equal weight. See README for the method and caveats.

Current judge/rubric version: `opus/fc13f3e4`. Only runs made with current task fixtures and this judge version are listed unless the leaderboard is built with `--any-version`.

| # | Model | Rating | Tasks | Runs | Pass rate | Median wall s | Cost / task (USD) | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | Judge |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `qwen4-35b-nvfp4@claude-code` | **97.8** | 8/8 | 16 | 100% | 42 | 0.0000 | 91 | 100 | 96 | 97 | 98 | 100 | 100 | 100 | opus/fc13f3e4 |
| 2 | `haiku@claude-code` | **97.6** | 8/8 | 17 | 100% | 9 | 0.0042 | 88 | 100 | 92 | 100 | 100 | 100 | 100 | 100 | opus/fc13f3e4 |
| 3 | `qwen4-35b-nvfp4@pi` | **96.8** | 8/8 | 16 | 100% | 16 | 0.0000 | 91 | 100 | 92 | 98 | 97 | 100 | 96 | 100 | opus/fc13f3e4 |

\* rating covers only the tasks listed under Tasks; compare full-coverage models only.

Tasks: T1 = summary; T2 = extraction; T3 = copyreview; T4 = port; T5 = tests; T6 = plan; T7 = web; T8 = repo

Cost: Claude Code `total_cost_usd` for models with `cost: reported`; 0 for local models (`cost: zero`); `n/a` when the harness reports no cost.
