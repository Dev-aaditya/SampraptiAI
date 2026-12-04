# SampraptiAI — Milestone 1

Fresh Windows + VS Code project foundation for Python 3.11. M1 includes Pydantic v2 schemas, persistent SQLite consultation sessions, a FastAPI health endpoint and consultation start endpoint, and basic tests. No Ayurvedic rules, red-flag logic, seasonal classifications, or recommendations are included.

## Setup in PowerShell

Open this `samprapti-ai` folder in VS Code. In its terminal:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` in that terminal, then activate again. The app reads `SAMPRAPTIAI_DATABASE_PATH` from the environment; the default database is `samprapti_ai.db` in the current working directory.

## Run

From the project root, start the backend:

```powershell
python -m uvicorn backend.main:app --reload
```

Open `http://127.0.0.1:8000/health` for health status and `http://127.0.0.1:8000/docs` for the interactive API. Create a session with:

```powershell
$body = @{ language = 'en'; complaint = 'Occasional discomfort'; region = 'Pune' } | ConvertTo-Json
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/consultation/start -ContentType 'application/json' -Body $body
```

Use language code `en` or `hi`; region is required and is stored as provided. M1 does not interpret either field.

## Tests

```powershell
python -m pytest
```

## M1 assumptions

- SQLite stores a versioned-by-schema JSON payload per session, with indexed identity and timestamps in table columns; no migrations are needed for this initial milestone.
- `region` is required because the project brief says never to assume it. M1 stores it but does not map it to an Ayurvedic ritu.
- New sessions begin in `INITIAL`. Safety screening and all subsequent workflow transitions are reserved for later milestones.
- The database location is configurable through `SAMPRAPTIAI_DATABASE_PATH`; no `.env` loader is needed in M1 because the documented default works directly.
