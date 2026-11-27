# checkpoints/

One folder per step of Part A. Each `<step>/code/` is the **complete, runnable app at the end of that
step**: use it to check your work, or copy it over `my-coach/` if you fall behind.

Folders are named by **step**, not by module number. Module 1 covers two steps, and Module 5 ends with
the shipped app.

| Folder | Module | What this step adds | `pytest -q` |
|---|---|---|---|
| `00-start` | Setup | The starter: `/score` is a stub, `/progress` is missing, a seeded bug, a messy function, a skeleton `CLAUDE.md` | 3 passed |
| `01-understand-claudemd` | M1 · Understand & Plan | A completed `CLAUDE.md` | 3 passed |
| `02-plan-mode` | M1 · Understand & Plan | `plans/001-progress-endpoint-plan.md` (no app code changed) | 3 passed |
| `03-build-test-debug-refactor` | M2 · Build · Test · Debug · Refactor | `/score` and `/progress` built, `compute_total()` fixed, `format_scorecard()` refactored, `tests/test_score.py` | 7 passed |
| `04-hooks` | M3 · Hooks | `.claude/settings.json` + `block_env.py` (PreToolUse) + `checks.py` (PostToolUse) | 7 passed |
| `05-mcp` | M4 · MCP | `mcp/server.py` (`list_guides`, `get_guide`) + `.mcp.json` | 7 passed |
| `06-skills-slash-subagents` | M5 · Skills, Commands & Subagents | `.claude/skills/interview-coach/` + `.claude/commands/ship.md` and `report.md` | 7 passed |
| `07-ship` | M5 · end of Part A | ✅ The finished app, shipped with `/ship` | 7 passed |

Part B (Modules 6–8) is in the separate **acme-support-desk** repo.

## Catch up

```bash
cp -r checkpoints/<folder>/code/. my-coach/                       # macOS/Linux
Copy-Item -Recurse -Force checkpoints\<folder>\code\* my-coach\    # Windows (PowerShell)
```

## See exactly what a step changed

```bash
diff -r checkpoints/02-plan-mode/code checkpoints/03-build-test-debug-refactor/code
```
