# FDE Interview Prep Assistant · checkpoint `00-start`

**Setup.** This folder is the **starting point**: copy it to `my-coach/` and build from here.

A small FastAPI app that runs mock forward-deployed-engineer interviews and scores answers against a rubric. It's the Part A practice app for the *AI-Assisted Coding with Claude Code* session. The step-by-step tasks are in `TASKS.md` at the root of the repo.

## What's waiting for you, on purpose

- 🐞 a **seeded bug** in `app/scoring.py` → `compute_total()` (found with a test in M2)
- 🧹 an **ugly function** `app/scoring.py` → `format_scorecard()` (refactored in M2)
- 📝 a **skeleton `CLAUDE.md`** (completed in M1)
- 🚧 the `POST /score` stub and the missing `GET /progress` (M2)

## Run it

If you followed the repo's Quick start, the virtual environment already exists at the repo root: just activate it. Otherwise, from this folder:

```bash
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q                         # 3 passed
uvicorn app.main:app --reload     # open http://127.0.0.1:8000/docs
```

No API key needed: without one, scoring uses an offline mock. For real scoring, copy `.env.example` to `.env` and add an OpenAI key. (Claude Code signs in separately, with your Anthropic account.)

## Endpoints at this checkpoint

| Endpoint | State |
|---|---|
| `GET /health`, `GET /rounds`, `GET /questions` | ✅ working |
| `POST /score` | 🚧 stub: returns a placeholder until you build it in M2 |
| `GET /progress` | ❌ not there yet: planned in M1, built in M2 |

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

**Next:** M1 · Understand & Plan.
