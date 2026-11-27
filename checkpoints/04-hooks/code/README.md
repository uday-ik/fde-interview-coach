# FDE Interview Prep Assistant · checkpoint `04-hooks`

**M3 · Hooks.** This folder is the app with two hooks: one blocks reading `.env`, one runs `ruff` + `mypy` after every edit.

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

## Added in this step

| Path | What it is |
|---|---|
| `.claude/settings.json` | Registers both hooks |
| `.claude/hooks/block_env.py` | PreToolUse: refuses reads of `.env` (exit code 2), allows `.env.example` |
| `.claude/hooks/checks.py` | PostToolUse: runs `ruff` then `mypy`, reports problems back to Claude |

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

**Next:** M4 · MCP.
