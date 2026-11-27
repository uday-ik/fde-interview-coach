# fde-interview-coach

The practice repo for **Part A** of *AI-Assisted Coding with Claude Code* (FDE program, Week 1).

You start from a half-finished Python app, the **FDE Interview Prep Assistant**, and finish it with
[Claude Code](https://code.claude.com/docs) as your pair programmer. Each module teaches one way of
working with an AI coding agent: understand and plan, build and test, set guardrails, give it your own
tools, and package your routines. By the end the app is finished, tested and shipped as a pull request.

Every step has a finished **checkpoint**, so you can always check your work or catch up.

## The two repos

The session uses two repos. Clone both before class.

| Repo | Language | Part | What you do |
|---|---|---|---|
| **fde-interview-coach** (this one) | Python + FastAPI | **A · Build from scratch** (Modules 1–5) | Finish your own app. You choose the stack and set the rules |
| **acme-support-desk** (separate repo; clone it next to this one) | Java + Spring Boot | **B · Land in an existing codebase** (Modules 6–8) | Join a client's codebase you've never seen and ship a ticket, spec first |

The point of doing both: as a forward-deployed engineer (FDE) you don't pick the client's stack.
The habits you practise here on Python transfer to Java, or to any language.

## What the app does

A small web API that runs mock FDE interviews:

| Endpoint | What it does | At the start |
|---|---|---|
| `GET /health` | Liveness check | ✅ works |
| `GET /rounds` | The four round types (decomposition, behavioral, system-design, client-roleplay) | ✅ works |
| `GET /questions?round=…` | Practice questions for one round | ✅ works |
| `POST /score` | Scores an answer against a four-category rubric (out of 20) and saves it | 🚧 stub, you build it in M2 |
| `GET /progress` | Rounds practised + average score | ❌ missing, you plan it in M1 and build it in M2 |

Also waiting for you, on purpose: a **seeded bug** in `compute_total()`, an **ugly function**
`format_scorecard()` to refactor, and a **skeleton `CLAUDE.md`** to complete.

No API key is needed. Without one, the app scores answers with an offline mock, and every test passes.
(For real scoring, copy `.env.example` to `.env` and add an OpenAI key. Claude Code itself is separate
and signs in with your Anthropic account.)

## Prerequisites

- **Python 3.11+**: `python --version`
- **Claude Code**: `claude --version` ([install guide](https://code.claude.com/docs))
- **Git**, and optionally the **GitHub CLI** (`gh auth status`) so `/ship` can open a pull request in M5
- For Part B (the other repo): **JDK 21**

## Quick start

From the root of this repo:

**macOS / Linux**
```bash
cp -r checkpoints/00-start/code my-coach
cd my-coach
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q                          # 3 passed
uvicorn app.main:app --reload      # open http://127.0.0.1:8000/docs
```

**Windows (PowerShell)**
```powershell
Copy-Item -Recurse checkpoints\00-start\code my-coach
cd my-coach
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pytest -q                          # 3 passed
uvicorn app.main:app --reload      # open http://127.0.0.1:8000/docs
```

`my-coach/` is your working copy (it's gitignored). Open **`my-coach` as the folder in VS Code** and
start Claude Code there. The virtual environment lives inside `my-coach` (VS Code picks it up
automatically). To catch up, copy a checkpoint's files *over* `my-coach` (see below); don't delete
the folder, or you'll have to recreate the venv.

## What to do

**[TASKS.md](TASKS.md)** has every task in order: the goal, the prompt to give Claude Code, what you
should see, how to check it yourself, and the checkpoint with the answer.

| Module | Task | Checkpoint (the answer) |
|---|---|---|
| Setup | Run the starter app | `checkpoints/00-start` |
| **M1 · Understand & Plan** | Let Claude explain the repo, write `CLAUDE.md`, plan `/progress` in Plan Mode | `01-understand-claudemd`, `02-plan-mode` |
| **M2 · Build · Test · Debug · Refactor** | Build `/score` + `/progress`, catch the bug with a test, fix it, refactor | `03-build-test-debug-refactor` |
| **M3 · Hooks** | Block reads of `.env`; lint + type-check every edit automatically | `04-hooks` |
| **M4 · MCP** | Serve the interview guides as tools Claude can call (instructor demo; optional hands-on after class) | `05-mcp` |
| **M5 · Skills, Commands & Subagents** | A coaching Skill, a `/ship` command, a subagent; ship the app | `06-skills-slash-subagents`, `07-ship` |
Part B (Modules 6–8) is in the **acme-support-desk** repo. After class, the Week 1 assignment is in its own repo,
**[quickbasket-assignment](https://github.com/uday-ik/quickbasket-assignment)**: understand a codebase you've never seen and answer questions about it.

## How checkpoints work

`checkpoints/<step>/code/` is the complete app at the end of that step. Folders are named by **step**,
not by module number (M1 spans two folders). See [checkpoints/README.md](checkpoints/README.md) for
what each one adds.

**Fell behind or broke something?** Copy the checkpoint over your working copy and carry on:
```bash
cp -r checkpoints/03-build-test-debug-refactor/code/. my-coach/                      # macOS/Linux
Copy-Item -Recurse -Force checkpoints\03-build-test-debug-refactor\code\* my-coach\   # Windows
```

**See what a step changed:**
```bash
diff -r checkpoints/02-plan-mode/code checkpoints/03-build-test-debug-refactor/code
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `claude` not recognised | Open a **new** terminal after installing. Still failing: reinstall and check PATH |
| `python` not recognised (Windows) | Re-run the Python installer, choose *Modify*, tick "Add to PATH" |
| `pip install` fails | Activate the venv first; the prompt should show `(.venv)` |
| Port 8000 in use | `uvicorn app.main:app --reload --port 8001` |
| A hook or MCP server isn't picked up | Restart Claude Code. Hooks, Skills, commands and `.mcp.json` load when a session starts |
| Hooks don't fire in the VS Code extension | Reopen the folder (the workspace loads `.claude/`), or use the terminal CLI |
| The checks hook does nothing | `ruff`/`mypy` aren't installed in the active venv. It skips with a hint by design |
| Running the tests changed `data/results.json` | Expected: scoring saves results. `git checkout -- data/results.json` in a checkpoint restores it |
