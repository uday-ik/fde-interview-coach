# FDE Interview Prep Assistant · checkpoint `07-ship`

**M5 · end of Part A.** This folder is ✅ the **finished app**: every Part A module applied, all tests green, shipped with `/ship`.

A small FastAPI app that runs mock forward-deployed-engineer interviews and scores answers against a rubric. It's the Part A practice app for the *AI-Assisted Coding with Claude Code* session. The step-by-step tasks are in `TASKS.md` at the root of the repo.

## Run it

If you followed the repo's Quick start, the virtual environment already exists at the repo root: just activate it. Otherwise, from this folder:

```bash
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q                         # 7 passed
uvicorn app.main:app --reload     # open http://127.0.0.1:8000/docs
```

No API key needed: without one, scoring uses an offline mock. For real scoring, copy `.env.example` to `.env` and add an OpenAI key. (Claude Code signs in separately, with your Anthropic account.)

## Endpoints at this checkpoint

| Endpoint | State |
|---|---|
| `GET /health`, `GET /rounds`, `GET /questions` | ✅ working |
| `POST /score` | ✅ scores an answer on four categories (out of 20) and saves it to `data/results.json` |
| `GET /progress` | ✅ rounds practised + average total |

## Everything added along the way

| What | Module | First appears in |
|---|---|---|
| `CLAUDE.md` completed | M1 | `checkpoints/01-understand-claudemd` |
| `plans/001-progress-endpoint-plan.md` | M1 | `checkpoints/02-plan-mode` |
| `/score` + `/progress` built, bug fixed, refactor, `tests/test_score.py` | M2 | `checkpoints/03-build-test-debug-refactor` |
| `.claude/settings.json` + `.claude/hooks/` | M3 | `checkpoints/04-hooks` |
| `mcp/server.py` + `.mcp.json` | M4 | `checkpoints/05-mcp` |
| `.claude/skills/interview-coach/`, `.claude/commands/ship.md`, `report.md` | M5 | `checkpoints/06-skills-slash-subagents` |

## Project layout

| Path | What it does |
|---|---|
| `app/main.py` | FastAPI routes |
| `app/models.py` | Pydantic schemas: the shape of every request and response |
| `app/data.py` | Loads `questions.json` and `rubric.md`; saves results |
| `app/scoring.py` | The scoring logic (mock scorer, or OpenAI when a key is set) |
| `app/config.py` | Model id, paths, the mock/real switch |
| `data/` | `questions.json`, `rubric.md` (four categories × 5 points), `results.json` |
| `resources/` | Interview guides in Markdown (served over MCP from M4) |
| `tests/` | pytest |

**Next:** Part B, in the acme-support-desk repo.

Part B continues in the **acme-support-desk** repo: a client's Java service, where the same habits ship a ticket spec-first.
