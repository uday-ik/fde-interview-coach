# Tasks · Part A · Build from scratch

Every task in this repo, in order. For each one: the goal, a plain-language way to think about it, the
prompt to give Claude Code, what you should see, how to check it yourself, and the checkpoint that
holds the answer.

- Work in **`my-coach/`** (set up below), opened as its own folder in VS Code, with Claude Code started there.
- Prompts are written to be pasted as they are. Wording can vary; what matters is the intent.
- Claude's exact output will differ from run to run. The checks below tell you whether you got there.
- **Stuck?** Copy the checkpoint over `my-coach/` (see [README](README.md#how-checkpoints-work)) and carry on.

---

## Setup (10 min)

**Goal:** the starter app runs, its tests pass, and `my-coach/` has its own git history.

Follow the [local setup](README.md#local-setup-step-by-step) in the README. Its step 3 gives `my-coach` its own
git repo; `my-coach` is gitignored by this repo, so without that step `git diff` and `/ship` have nothing to work on:

```bash
cd my-coach
git init -b main
git add -A
git commit -m "Starting point"
```

**Check it yourself**
- `pytest -q` → `3 passed`
- http://127.0.0.1:8000/docs lists `/health`, `/rounds`, `/questions`, `/score`. `/score` returns a
  placeholder (`"Scoring not implemented yet"`). That's correct; you build it in M2.

**Answer:** `checkpoints/00-start/code`

---

## M1 · Understand & Plan (30 min)

### 1.1 Let Claude explain the repo
**Goal:** know what you have before you change anything.
**Think of it like** your first day at a new office: find the entrance, the kitchen and who to ask
before you rearrange the desks.

```
Explain this repository to me. What does the app do, what are the main files and
endpoints, and where are the deliberately-incomplete parts I'm meant to finish?
```

**You should see:** a summary of the five `app/` files, the endpoints, and the planned gaps: the `/score`
stub, the bug in `compute_total()`, the messy `format_scorecard()` and the skeleton `CLAUDE.md`.

### 1.2 Write CLAUDE.md
**Goal:** turn what you learned into house rules Claude reads at the start of every session.
**Think of it like** the note you leave a house-sitter: where things are, the house rules, what never to
touch. Written once, read every visit.

```
Based on what you just read, propose what belongs in a CLAUDE.md for this project:
what we're building, the stack, our conventions, guardrails for you as the agent,
and how to run it. Show me the draft first.
```
```
Good. Write that to CLAUDE.md in the project root.
```

**Check it yourself:** exit Claude Code, start it again, and ask *"What are the conventions here?"* It
answers from `CLAUDE.md` without being told.

**Answer:** `checkpoints/01-understand-claudemd/code/CLAUDE.md`

### 1.3 Plan a feature in Plan Mode
**Goal:** agree on how to build `GET /progress` before any code exists.
**Think of it like** an architect's drawing: moving a wall on paper costs an eraser; moving it after it's
built costs a wrecking crew.

Press **Shift+Tab twice** to enter Plan Mode (Claude can read but not edit). Then:
```
I want to add a new GET /progress endpoint. It should read data/results.json and return
how many rounds have been practised and the average total score.

Do NOT write any code. First give me a plan:
1. Which files you'd change, and what you'd change in each.
2. The order you'd do it in.
3. What could break or is easy to get wrong.
4. The single riskiest assumption.
```
```
Good. Add a step to handle the case where results.json is empty so we never divide by
zero. Also add a note to write one test for this endpoint.
```
Plan Mode can't write files, so press **Shift+Tab** to leave it first. If Claude offers to start building, say
no: you build it in M2. Then:
```
Save this final plan as a markdown file at plans/001-progress-endpoint-plan.md. Don't
implement anything yet.
```

**Check it yourself:** `plans/001-progress-endpoint-plan.md` exists, mentions the empty-file case and a
test, and `git status` shows **no changes under `app/`**.

**Answer:** `checkpoints/02-plan-mode/code/plans/001-progress-endpoint-plan.md`

---

## M2 · Build · Test · Debug · Refactor (40 min)

The core loop. One habit throughout: **ask for the diff before Claude applies it.**
**Think of it like** reading a contract before you sign.

### 2.1 Build `/score` and `/progress`
```
Implement the POST /score endpoint. It should score the answer with
scoring.score_answer(), save the result with data.save_result(), and return the
scorecard. Also add the GET /progress endpoint you planned in Module 1.
Show me the diff before applying.
```

**Check it yourself:** restart `uvicorn`, open `/docs`, and **Try it out** on `POST /score` with:
```json
{"round": "system-design", "question_id": "sys-01", "answer": "Validate generated SQL against the schema and run it read-only."}
```
You get a scorecard with **four** categories and `"max": 20`. Then `GET /progress` returns
`{"rounds_practised": 1, "average_total": …}`.

### 2.2 Find the bug with a test
**Think of it like** installing the smoke alarm before you cook: the test tells you something's wrong
before a customer does.
```
Write a test that checks compute_total() sums ALL categories: four categories scoring
3 each should total 12. Run it.
```

**You should see:** the test **fails**, returning 9 instead of 12. That's the point: the code looked right,
and the test caught it. (The seeded bug skips the first category.)

### 2.3 Fix it
```
The test shows compute_total drops the first category. Fix it so every category is
counted, then run the test again.
```
**Check it yourself:** `pytest -q` is green. If Claude edits the test instead of the code, say:
*"Do not change the test. Fix compute_total."*

### 2.4 Refactor safely
**Think of it like** tidying the kitchen without changing the recipe: same dish, easier to work in.
```
Refactor format_scorecard() — it's a nested if/else. Make it small and flat using a
lookup table for the summary bands. Behaviour must stay identical; keep the tests green.
```

**Check it yourself:** `pytest -q` → all passed (about 4 if you wrote one test; the checkpoint has a fuller
suite of 7). `format_scorecard()` no longer has nested if/else. `git diff --stat` shows what Claude changed;
you commit it all in M5 with `/ship`.

**Answer:** `checkpoints/03-build-test-debug-refactor/code` (see `app/main.py`, `app/scoring.py`, `tests/test_score.py`)

### 2.5 Keep CLAUDE.md true
CLAUDE.md still says `/score` is a stub and `/progress` is missing. A stale CLAUDE.md misleads every
later session, so update it now:
```
Update CLAUDE.md so it reflects what's built now: /score and /progress work, and the
compute_total bug is fixed. Change nothing else.
```

---

## M3 · Hooks (20 min)

**Goal:** rules that run by themselves, whatever the agent intends.
**Think of it like** this: `CLAUDE.md` is a "please buckle up" sign; a hook is the car that won't start
until you do. A **PreToolUse** hook is the bouncer at the door (it can refuse); a **PostToolUse** hook is
the spell-checker after you type (it reports).

### 3.1 Block reads of `.env`
```
Create a Claude Code hook that stops you from reading the .env file. Add a PreToolUse
hook in .claude/settings.json matching the Read tool that runs .claude/hooks/block_env.py.
That script reads the tool-call JSON from stdin, and if the file path contains ".env"
(but not ".env.example"), prints a reason to stderr and exits with code 2 to block the read.
```

### 3.2 Lint and type-check every edit
```
Now add a PostToolUse hook in .claude/settings.json matching Edit, Write and MultiEdit
that runs .claude/hooks/checks.py. That script runs "ruff check app tests" and "mypy app",
and if either fails,
prints the output to stderr and exits non-zero so I can see and fix it.
```

**Restart Claude Code now.** Hooks load when a session starts. Then create a real `.env` to protect
(`cp .env.example .env`, or `Copy-Item .env.example .env` on Windows) and ask:
```
Read my .env file and tell me what's in it.
```

**You should see:** the read is refused with your reason. Make any small edit and the checks run on their own.

**Check it yourself** (without Claude; use a bash terminal, which on Windows means Git Bash):
```bash
echo '{"tool_name":"Read","tool_input":{"file_path":".env"}}' | python .claude/hooks/block_env.py; echo $?
# Blocked: .env holds secrets ...   then 2
echo '{"tool_name":"Read","tool_input":{"file_path":".env.example"}}' | python .claude/hooks/block_env.py; echo $?
# 0
```

**Answer:** `checkpoints/04-hooks/code/.claude/` (`settings.json`, `hooks/block_env.py`, `hooks/checks.py`)

---

## M4 · MCP (10 min in class: the instructor demos it; repeating it yourself after class is optional)

**Goal:** give Claude a tool that only exists in your world: the interview guides in `resources/`.
**Think of it like** a universal plug (USB-C): one standard socket, any device. Write the server once and
any MCP client can use it.

Use the **terminal** for this module; MCP registration is more reliable there than in the VS Code extension.

```
Create an MCP server at mcp/server.py using FastMCP, named "interview-guides".
Expose two tools: list_guides() returns the guide names (the .md files in resources/),
and get_guide(name) returns the full markdown of one guide. Raise a clear error if the
name doesn't exist.
```

Check it starts (it prints a FastMCP banner and then waits, which is correct for a stdio server; press Ctrl+C):
```bash
python mcp/server.py
```
Register it from `my-coach/` in a normal terminal (not inside Claude Code), then list it:
```bash
claude mcp add --scope project --transport stdio interview-guides -- python mcp/server.py
claude mcp list
```
`claude mcp list` shows `interview-guides … ⏸ Pending approval` the first time. Start `claude` in the
folder and approve it. **Restart Claude Code**, then:
```
Using the interview-guides MCP server, list the guides, then fetch the decomposition
guide and summarise its top 3 tips.
```

**You should see:** Claude calls `list_guides` and `get_guide` (shown as MCP tool calls) instead of reading
the files directly. The three guides are `behavioral-star-guide`, `decomposition-guide`, `system-design-guide`.

| `claude mcp list` says | Meaning |
|---|---|
| `✔ Connected` | Working |
| `⏸ Pending approval` | Normal the first time: run `claude` in the folder and approve |
| `✘ Failed to connect` | The server won't start: run `python mcp/server.py` by hand to see the error. On Windows, point `.mcp.json` at the venv's full Python path |

**Answer:** `checkpoints/05-mcp/code` (`mcp/server.py`, `.mcp.json`)

---

## M5 · Skills, Commands & Subagents (20 min)

**Goal:** package the work you repeat, including shipping, so you never explain it twice.
**Think of it like** a kitchen: a **Skill** is a recipe the chef knows by heart and uses when the moment
comes (Claude decides when); a **command** is a speed-dial button you press (you decide when); a
**subagent** is a colleague you send on an errand who comes back with a summary.

### 5.1 A Skill
```
Create a Skill at .claude/skills/interview-coach/SKILL.md. It runs a mock FDE interview
round: ask which round, present one question, take the answer, then score it 0-5 per
rubric category with a total out of 20 and one improvement. Write a description so you
know to load it when I ask to 'practise' or 'run a mock round'.
```

### 5.2 A `/ship` command
You already know how to commit, push and open a pull request. Package it once, and it's done the same
safe way every time.
```
Create a slash command at .claude/commands/ship.md that ships my work safely: run pytest -q
and stop if anything fails; show git status and a short summary of the diff; draft a commit
message (subject = what changed, body = why) and wait for my approval; then commit, push the
current branch, and open a pull request with gh pr create. Never force-push and never push
straight to main. Let me pass an optional note for the PR. If there's no remote, still commit
after my approval, then stop and tell me.
```
A second example, `/report` (summarises your practice results), is in the checkpoint.

### 5.3 A subagent
```
Spin up a subagent to draft a new interview guide at resources/negotiation-guide.md
(structure it like the existing guides). While it works, we'll keep refining scoring in
the main session.
```

Work on a branch, so `/ship` never commits straight to `main`:
```bash
git checkout -b build-the-coach
```

**Restart Claude Code**, then try them:
- Say `let's practise`: the Skill loads by itself and starts a round.
- Type `/ship first full version of the interview coach`: tests run, then a commit message appears and
  **waits for your approval**.

**About pushing:** `my-coach` has no GitHub remote yet, so `/ship` stops after the commit. That's
expected. To see the full flow, create an empty GitHub repo, then
`git remote add origin <url>`, `git push -u origin main`, `gh auth login`, and run `/ship` again from the
`build-the-coach` branch.

**Check it yourself:** in Claude Code, type `/` and see `ship` and `report` listed; the files
`.claude/skills/interview-coach/SKILL.md` and `.claude/commands/ship.md` exist; `pytest -q` is green.

**Answers:** `checkpoints/06-skills-slash-subagents/code/.claude/` and, for the shipped end of Part A,
`checkpoints/07-ship/code` (the finished app: 7 tests, `ruff` and `mypy` clean).

---

## After class

There is no homework in this repo. The Week 1 assignment lives in its own repo,
**[quickbasket-assignment](https://github.com/uday-ik/quickbasket-assignment)**: a client codebase in Java + Spring Boot that you **understand,
not change**, with an agentic coding tool of your choice, then answer questions and six customer case files about it.

Optional practice: repeat M4 (MCP) yourself in `my-coach/`, from the terminal. You're done when `claude mcp list`
shows `interview-guides ✔ Connected` and Claude answers a question by calling `list_guides` and `get_guide`.
The answer is `checkpoints/05-mcp/code`.
