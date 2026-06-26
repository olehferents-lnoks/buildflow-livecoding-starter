# BuildFlow — Starter Repo

A trimmed-down slice of a construction project-management tool. It has a
**Django + DRF** backend and a **React + TypeScript + Ant Design** frontend.
You'll extend it during the interview.

> Production runs on PostgreSQL; this starter uses SQLite so it runs with zero
> setup. Everything else mirrors the real stack.

## What's here

```
starter-repo/
├── backend/     Django + Django REST Framework API
└── frontend/    Vite + React + TypeScript + Ant Design
```

The app shows a list of project tasks. The backend exposes a `tasks` endpoint
that already supports a couple of filters; the frontend renders the list with a
status filter.

## Quick start (Docker — recommended)

The fastest way to run everything — no Python or Node setup, no virtualenv, one
command. You just need Docker Desktop (or Docker Engine + Compose v2).

```bash
docker compose up
```

This builds both services, runs migrations, and seeds sample data, then serves:

- **The app:** http://localhost:5173
- **The API:** http://localhost:8000/api/tasks/

Your local files are mounted into the containers and both servers hot-reload, so
editing code — and your AI tooling — works exactly as it would natively. Stop with
`Ctrl-C`. If port 8000 or 5173 is taken, override it:

```bash
BACKEND_PORT=8010 FRONTEND_PORT=5174 docker compose up
```

Prefer running it yourself without Docker? See **Manual setup** below.

## Manual setup (without Docker)

Prerequisites: Python 3.10+ and Node 18+.

### Run the backend (terminal 1)

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed            # loads sample projects + tasks
python manage.py runserver       # http://localhost:8000
```

Quick check:

```bash
curl "http://localhost:8000/api/tasks/"
curl "http://localhost:8000/api/tasks/?status=done"
```

### Run the frontend (terminal 2)

```bash
cd frontend
npm install
npm run dev                      # http://localhost:5173
```

The Vite dev server proxies `/api` to the Django backend, so no CORS setup is
needed. Open http://localhost:5173 and you should see the task list.

## API quick reference

`GET /api/tasks/` returns a paginated list of tasks. Supported query params:

| Param     | Example            | Effect                          |
|-----------|--------------------|---------------------------------|
| `status`  | `?status=done`     | Only tasks with that status     |
| `project` | `?project=1`       | Only tasks in that project      |

Statuses: `todo`, `in_progress`, `blocked`, `done`.
