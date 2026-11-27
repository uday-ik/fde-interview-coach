# fde-interview-coach

The practice repo for **Part A** of *AI-Assisted Coding with Claude Code* (FDE program, Week 1).

You start from a half-finished Python app, the **FDE Interview Prep Assistant**, and finish it with
[Claude Code](https://code.claude.com/docs/en/overview) as your pair programmer. Each module teaches one way of
working with an AI coding agent: understand and plan, build and test, set guardrails, give it your own
tools, and package your routines. By the end the app is finished, tested and shipped.

Every step has a finished **checkpoint**, so you can always check your work or catch up.

## The three repos

| Repo | Language | Used in | What you do |
|---|---|---|---|
| **fde-interview-coach** (this one) | Python + FastAPI | **Part A · Build from scratch** (Modules 1–5) | Finish your own app. You choose the stack and set the rules |
| **[acme-support-desk](https://github.com/uday-ik/acme-support-desk)** | Java 21 + Spring Boot | **Part B · Land in an existing codebase** (Modules 6–8) | Join a client's codebase you've never seen and ship a ticket, spec first |
| **[quickbasket-assignment](https://github.com/uday-ik/quickbasket-assignment)** | Java 21 + Spring Boot | **The Week 1 assignment**, self-study after class | Understand a bigger client codebase and explain six customer complaints. No code changes |

Clone the first two before class, side by side in one folder. The point of doing both parts: as a
forward-deployed engineer (FDE) you don't pick the client's stack. The habits you practise here on
Python transfer to Java, or to any language.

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
and signs in with your Anthropic account. An OpenAI key can't run Claude Code.)

## Prerequisites

| What | Get it | Check it |
|---|---|---|
| **Claude Code**, signed in. Needs a Claude Pro or Max plan, or an Anthropic API key | [VS Code extension](https://marketplace.visualstudio.com/items?itemName=anthropic.claude-code) (recommended) or the [terminal install](https://code.claude.com/docs/en/quickstart) | `claude --version`, then `claude`: it shows a prompt without asking you to log in |
| **Python 3.11 or newer** | [python.org](https://www.python.org/downloads/). On Windows, tick *Add Python to PATH* | `python --version` |
| **git** | [git-scm.com](https://git-scm.com/downloads) | `git --version` |
| **VS Code** | [code.visualstudio.com](https://code.visualstudio.com) | Opens a folder |
| **GitHub CLI** (optional) | [cli.github.com](https://cli.github.com), then `gh auth login` | `gh auth status`. Only needed if `/ship` should open a real pull request in M5 |
| **JDK 21** (for Part B, the other repo) | [Temurin 21](https://adoptium.net/temurin/releases/?version=21). On Windows, tick *Set JAVA_HOME* | `java -version` |

## Local setup, step by step

About 15 minutes, mostly waiting for pip. Open a **new** terminal in the folder where you keep your projects. On Windows use PowerShell.

**1. Get the repo**
```bash
git clone https://github.com/uday-ik/fde-interview-coach.git
cd fde-interview-coach
```

**2. Make your working copy, `my-coach`.** The original in `checkpoints/` stays untouched as a backup.
```bash
cp -r checkpoints/00-start/code my-coach                 # macOS/Linux
Copy-Item -Recurse checkpoints\00-start\code my-coach    # Windows (PowerShell)
cd my-coach
```

**3. Give `my-coach` its own git history.** `my-coach/` is gitignored by this repo, so without this step
`git diff` and `/ship` have nothing to work on.
```bash
git init -b main
git add -A
git commit -m "Starting point"
```
If git asks who you are: `git config --global user.name "Your Name"` and
`git config --global user.email you@example.com`, then commit again.

**4. Create and activate a virtual environment** (the app's own private Python)
```bash
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
.venv\Scripts\activate           # Windows
```
Your prompt now starts with `(.venv)`.

**5. Install the packages** (about 7 minutes the first time)
```bash
pip install -r requirements.txt
```

**6. Check it works**
```bash
pytest -q                          # 3 passed
uvicorn app.main:app --reload      # open http://127.0.0.1:8000/docs, then stop it with Ctrl+C
```
`/docs` lists `/health`, `/rounds`, `/questions` and `/score`. `/score` returns a placeholder and
`/progress` doesn't exist yet. That's correct: you build them in M2.

**7. Open `my-coach` itself in VS Code** (File > Open Folder) and start Claude Code there. The virtual
environment lives inside `my-coach`, and VS Code picks it up automatically. To catch up later, copy a
checkpoint's files *over* `my-coach` (see below); don't delete the folder, or you'll have to recreate the venv.

## What to do

**[TASKS.md](TASKS.md)** has every task in order: the goal, the prompt to give Claude Code, what you
should see, how to check it yourself, and the checkpoint with the answer. The session's demo guide has
the same steps with screenshots.

| Module | Task | Checkpoint (the answer) |
|---|---|---|
| Setup | Run the starter app | `checkpoints/00-start` |
| **M1 · Understand & Plan** | Let Claude explain the repo, write `CLAUDE.md`, plan `/progress` in Plan Mode | `01-understand-claudemd`, `02-plan-mode` |
| **M2 · Build · Test · Debug · Refactor** | Build `/score` + `/progress`, catch the bug with a test, fix it, refactor | `03-build-test-debug-refactor` |
| **M3 · Hooks** | Block reads of `.env`; lint + type-check every edit automatically | `04-hooks` |
| **M4 · MCP** | Serve the interview guides as tools Claude can call (instructor demo; optional hands-on after class) | `05-mcp` |
| **M5 · Skills, Commands & Subagents** | A coaching Skill, a `/ship` command, a subagent; ship the app | `06-skills-slash-subagents`, `07-ship` |

Part B (Modules 6–8) is in the **[acme-support-desk](https://github.com/uday-ik/acme-support-desk)** repo.

## For instructors: rehearse Part A end to end

Everything in Part A was run through Claude Code on a fresh copy of `00-start` before the first session,
and the steps in TASKS.md are the ones that worked. To prepare:

1. **Do the local setup above**, plus Part B's warm-up in the
   [acme-support-desk README](https://github.com/uday-ik/acme-support-desk#local-setup-step-by-step). Clone both
   repos into the same parent folder.
2. **Run every task in [TASKS.md](TASKS.md), in order, in `my-coach`.** After each module, compare your work
   with its checkpoint (`diff -r my-coach/app checkpoints/03-build-test-debug-refactor/code/app`) and run
   `pytest -q`. Claude's wording and code will differ from the checkpoint; behaviour and tests are what count.
3. **Rehearse M4 (MCP) from a terminal, not the VS Code extension.** The first `claude mcp list` shows
   `⏸ Pending approval`; start `claude` in `my-coach` and approve the server once. Note that
   `python mcp/server.py` prints a FastMCP banner and then waits: that's correct.
4. **Decide how M5's `/ship` ends.** With no remote, it commits and stops, which is enough for class. To show a
   real pull request, create an empty GitHub repo, then in `my-coach`: `git remote add origin <url>`,
   `git push -u origin main`, `gh auth login`, `git checkout -b build-the-coach`, and run `/ship`.
5. **Reset `my-coach` between rehearsals** (keeps the venv, drops everything Claude did):
   ```bash
   git checkout main
   git reset --hard $(git rev-list --max-parents=0 HEAD)     # back to "Starting point"
   git clean -fd                                             # removes plans/, .claude/, mcp/ and new files
   git branch -D build-the-coach                             # if you made it
   ```
   The same lines work in PowerShell. Also delete `.claude/settings.local.json` if you want Claude Code's permission prompts to appear again
   (it's gitignored, so `git clean -fd` keeps it), and remove the MCP server with
   `claude mcp remove interview-guides` if you registered it at user scope.
6. **In class, keep the checkpoints ready.** If a live step goes wrong, copy the module's checkpoint over
   `my-coach` and carry on (commands below). Learners can do the same.

Timings from the rehearsal run: M1 about 30 min, M2 about 40, M3 about 20, M4 about 10 (demo), M5 about 20.

## How checkpoints work

`checkpoints/<step>/code/` is the complete app at the end of that step. Folders are named by **step**,
not by module number (M1 spans two folders). See [checkpoints/README.md](checkpoints/README.md) for
what each one adds.

**Fell behind or broke something?** Copy the checkpoint over your working copy and carry on. Run this
from the repo root (`fde-interview-coach/`):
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
| Claude Code asks you to log in | Run `claude` and sign in with your Claude account, or set an Anthropic API key ([authentication](https://code.claude.com/docs/en/iam)) |
| `python` not recognised (Windows) | Re-run the Python installer, choose *Modify*, tick "Add to PATH", or use `py` instead of `python` |
| "running scripts is disabled" when activating the venv (PowerShell) | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then activate again |
| "Permission denied … python.exe" when creating the venv | A venv is still active or locked. Open a new terminal, delete `.venv`, create it again |
| `pip install` fails | Activate the venv first; the prompt should show `(.venv)` |
| Port 8000 in use | `uvicorn app.main:app --reload --port 8001` |
| A hook, Skill, command or MCP server isn't picked up | Restart Claude Code. Hooks, Skills, commands and `.mcp.json` load when a session starts |
| Hooks don't fire in the VS Code extension | Reopen the folder (the workspace loads `.claude/`), or use the terminal CLI |
| The checks hook does nothing | `ruff`/`mypy` aren't installed in the active venv. It skips with a hint by design |
| `claude mcp list` says `✘ Failed to connect` | Run `python mcp/server.py` by hand to see the error. On Windows, point `.mcp.json` at the venv's full Python path (the demo guide shows how) |
| Running the tests changed `data/results.json` | It shouldn't: `tests/conftest.py` restores it after each test. If it did, `git checkout -- data/results.json` |
