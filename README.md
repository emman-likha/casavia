# Casavia

An SEO-focused website with its own CMS, a RAG chatbot, Google Analytics 4 and Sentry error monitoring. It is one repo (Next.js frontend + Django/Wagtail backend), runs locally in Docker Compose, and deploys through GitHub Actions.

- Full tool list: [docs/setup/TECH_STACK.md](docs/setup/TECH_STACK.md)
- Full setup and deploy guide: [docs/setup/Step-by-Step Guide Next.js + Wagtail SEO Site with RAG Chatbot.md](docs/setup/Step-by-Step%20Guide%20Next.js%20+%20Wagtail%20SEO%20Site%20with%20RAG%20Chatbot.md)
- GitHub Actions variables, secrets and server setup: [docs/GITHUB_ACTIONS_SETUP.md](docs/GITHUB_ACTIONS_SETUP.md)
- Where every environment variable comes from: [docs/setup/ENVIRONMENT_VARIABLES.md](docs/setup/ENVIRONMENT_VARIABLES.md)

## Tech stack

| Layer | Tools |
| --- | --- |
| Frontend | Next.js (App Router), React, TypeScript, Tailwind CSS |
| CMS + API | Django, Wagtail, Django Ninja |
| Database | PostgreSQL 16 + pgvector |
| Background jobs | Celery + Redis |
| RAG chatbot | LlamaIndex, sentence-transformers, Cloudflare Workers AI |
| Analytics | Google Analytics 4 |
| Error monitoring | Sentry |
| Testing | pytest (backend), Vitest + React Testing Library (frontend) |
| Infra | Docker Compose, Caddy, GitHub Actions, Oracle Cloud |

## Project layout

```text
casavia/
├── frontend/          # Next.js website
├── backend/           # Django + Wagtail
│   ├── config/        # settings, urls
│   ├── cms/           # page models + SEO fields
│   ├── chatbot/       # RAG ingestion, retrieval, chat API
│   ├── home/          # Wagtail home page
│   └── search/        # Wagtail search
├── infra/             # Caddyfile, postgres init.sql
├── scripts/           # helper scripts (tests)
├── docs/setup/        # tech stack and step-by-step guide
├── .github/workflows/ # ci.yml, deploy.yml
├── compose.yml        # local development
├── compose.prod.yml   # production
└── Makefile
```

## Prerequisites

- Git
- Docker Desktop (or Docker Engine on Linux)
- Node.js 20 LTS and npm
- Python 3.12
- A code editor such as VS Code

## Getting started

1. Clone the repo and create your environment file:

   ```bash
   cp .env.example .env
   ```

2. In `.env`, replace every `change-me` value. Generate strong values with:

   ```bash
   python -c "import secrets; print(secrets.token_urlsafe(50))"
   ```

3. Start everything, then (in a second terminal) run migrations and create your admin account:

   ```bash
   make up          # docker compose up --build
   make migrate
   make superuser   # first time only
   ```

### Running the frontend without Docker

Docker reads the root `.env` for every service. If you run `npm run dev` directly in `frontend/` instead, Next.js only reads env files inside `frontend/`, so create one there (keep `REVALIDATE_SECRET` the same as in the root `.env`):

```bash
cp frontend/.env.example frontend/.env.local
```

Docker Compose passes the root `.env` to the backend container. A Django process started directly from your terminal reads that terminal's environment variables.

### Running only the backend

`scripts/backend.sh` (Git Bash on Windows) starts the backend and runs migrations first:

```bash
./scripts/backend.sh          # or: make backend        - db, redis, Django and Celery in Docker
./scripts/backend.sh local    # or: make backend-local  - db and redis in Docker, Django and Celery from .venv
```

Local mode reads the root `.env` and points `DATABASE_URL`, `REDIS_URL` and `FRONTEND_INTERNAL_URL` at `localhost` (database on port 5433, Redis on 6379), so the root `.venv` needs the backend dependencies (`pip install -r backend/requirements.txt`). Stop it with Ctrl+C. In Docker mode Ctrl+C only stops the logs; stop the containers with `make down`.

If PostgreSQL, Redis and the Celery worker are already running in Docker, use `make backend-cli` to start just Django. Set `DJANGO_SECRET_KEY`, `DATABASE_URL` (Docker PostgreSQL at `127.0.0.1:5433`) and `REDIS_URL` (`redis://127.0.0.1:6379/0`) in that terminal first. The target uses `venv`, then `.venv`, then `python` on your PATH. Set `BACKEND_PYTHON` to use a different interpreter.

## Local URLs

| Service | URL |
| --- | --- |
| Website | http://localhost:3000 |
| Wagtail admin | http://localhost:8000/admin |
| API docs | http://localhost:8000/api/docs |

## Make commands

| Command | What it does |
| --- | --- |
| `make up` | Build and start all services |
| `make down` | Stop all services |
| `make recreate` | Rebuild and recreate every service except the database (data and uploads are kept) |
| `make migrate` | Run Django migrations |
| `make superuser` | Create a Wagtail admin user |
| `make test` | Run backend and frontend tests (`scripts/test.sh`) |
| `make test-backend` | Run backend tests only |
| `make test-frontend` | Run frontend tests only |
| `make logs` | Follow the logs of all services |
| `make backend` | Start only the backend in Docker (db, redis, Django, Celery) and run migrations |
| `make backend-local` | Start db and redis in Docker, run Django and Celery from the local `.venv` |
| `make backend-cli` | Run Django directly from the current terminal |

## Authoring CMS content

In Wagtail, edit the existing Home page and add a Guides Index page beneath it. Use the slug `guides` for the main listing at `/guides`. Create Article pages under the Guides Index and publish them when they are ready.

## Testing

Every new component or function gets its own folder with its unit tests (see [AGENTS.md](AGENTS.md)):

- Backend: `backend/<app>/tests/<name>/test_<name>.py`
- Frontend: `frontend/components/<Name>/<Name>.test.tsx` or `frontend/lib/<name>/<name>.test.ts` (this repo has no `src/` folder). Files Next.js requires in a fixed place, like `instrumentation.ts`, keep their test right next to them.

Run the tests with `scripts/test.sh` (on Windows, use Git Bash):

```bash
./scripts/test.sh                      # backend + frontend
./scripts/test.sh backend              # backend only
./scripts/test.sh frontend             # frontend only
./scripts/test.sh backend get_page     # only backend/*/tests/get_page/
./scripts/test.sh frontend ChatWidget  # only tests matching ChatWidget
```

Or use the Make shortcuts, which run the same script (from PowerShell too: on Windows the Makefile calls Git Bash at `C:/Program Files/Git/bin/bash.exe`; if yours is elsewhere, pass `BASH="path/to/bash.exe"`):

```bash
make test                          # backend + frontend
make test-backend                  # backend only
make test-frontend                 # frontend only
make test-backend NAME=get_page    # same as ./scripts/test.sh backend get_page
```

- Backend tests run inside the Docker `backend` container when it is running (`docker compose up -d`). Otherwise they run in the local `.venv`, which needs the dependencies (`pip install -r backend/requirements.txt`) and two exported variables, because Django reads its settings from the environment: `DJANGO_SECRET_KEY` (any value) and `DATABASE_URL` (a database you can reach from your computer, e.g. `postgresql://app:<password>@localhost:5432/app` while the Docker `db` service is up).
- Frontend tests use Vitest and React Testing Library (`cd frontend && npm test`). The config is in `frontend/vitest.config.mts`. CI runs them with `npm test -- --run`.
- The script exits with a non-zero code when any test fails.

Run the tests before pushing, since CI runs the same checks.

## Running the CI checks locally

CI ([.github/workflows/ci.yml](.github/workflows/ci.yml)) runs two jobs on every pull request and every push to `main`. Each job only runs when files in its folder changed. Run the same commands on your computer before pushing, so a red CI run never surprises you.

| Job | What CI runs | Environment in CI |
| --- | --- | --- |
| backend | `pip install -r requirements.txt`, `ruff check .`, `python manage.py migrate --noinput`, `pytest` | Python 3.12, a fresh `pgvector/pgvector:pg16` database, `DATABASE_URL` and `DJANGO_SECRET_KEY` only |
| frontend | `npm ci`, `npm run lint`, `npm run typecheck`, `npm test -- --run`, `npm run build` | Node.js 20, no `.env` values |

### Backend

**Option A: inside Docker (easiest).** It uses the containers you already run, with Python 3.12 like CI:

```bash
docker compose up -d db redis backend
docker compose exec backend ruff check .
docker compose exec backend python manage.py migrate --noinput
docker compose exec backend pytest
```

After changing `requirements.txt`, rebuild first with `docker compose up -d --build backend`, because CI always installs fresh. `migrate` runs against your development database; `pytest` creates its own separate test database.

**Option B: an exact copy of CI.** It uses a throwaway database with CI's names and passwords, and your local `.venv` (use Python 3.12 to match CI):

```bash
# 1. Start a throwaway database on port 5433 (5432 is used by the Compose db)
docker run --rm -d --name ci-db -p 5433:5432 \
  -e POSTGRES_DB=test -e POSTGRES_USER=test -e POSTGRES_PASSWORD=test \
  pgvector/pgvector:pg16
until docker exec ci-db pg_isready -U test; do sleep 1; done

# 2. Run the same steps as CI
cd backend
pip install -r requirements.txt
export DATABASE_URL=postgresql://test:test@localhost:5433/test
export DJANGO_SECRET_KEY=ci-secret
ruff check .
python manage.py migrate --noinput
pytest

# 3. Remove the database
docker stop ci-db
```

In PowerShell, set the variables with `$env:DATABASE_URL = "postgresql://test:test@localhost:5433/test"` and `$env:DJANGO_SECRET_KEY = "ci-secret"` instead of `export`, and write the `docker run` command on one line (or end lines with a backtick instead of `\`).

To fix lint errors automatically, run `ruff check . --fix` (inside the container: `docker compose exec backend ruff check . --fix`).

### Frontend

Run these in `frontend/`, in this order:

```bash
cd frontend
npm ci                 # clean install from package-lock.json, exactly like CI
npm run lint           # ESLint
npm run typecheck      # route types + TypeScript
npm test -- --run      # Vitest, once (without --run it keeps watching)
CI=true npm run build  # production build, with CI's output settings
```

- **Use Node.js 20, like CI.** Check with `node -v`. A newer Node version can hide problems that only show up in CI. With nvm-windows: `nvm install 20` then `nvm use 20`.
- `npm ci` deletes `node_modules` and reinstalls exactly what `package-lock.json` lists. If it fails because the lock file is out of sync, run `npm install` and commit the updated `package-lock.json`. The Docker `frontend` container keeps its own `node_modules`, so this doesn't affect it.
- The build prints `No auth token provided. Will not upload source maps` from Sentry. That's expected: only the Deploy workflow has the token.
- In PowerShell, run the build as `$env:CI = "true"; npm run build`.

### Everything in one go

With the Docker backend running:

```bash
docker compose exec backend sh -c "ruff check . && python manage.py migrate --noinput && pytest" \
  && (cd frontend && npm ci && npm run lint && npm run typecheck && npm test -- --run && npm run build) \
  && echo "All CI checks passed"
```

It stops at the first failing step, just like CI.

### Production images (what Deploy builds)

The Deploy workflow can't run locally, but you can check that its Docker images still build:

```bash
docker build ./backend
docker build --target prod ./frontend
```

### Passes locally but fails in CI?

| Cause | Fix |
| --- | --- |
| A new file isn't committed | Run `git status`: files marked `??` aren't pushed. Add and commit them. |
| `package-lock.json` or `requirements.txt` wasn't updated | Commit the lock file after `npm install`. Add new Python packages to `requirements.txt`. |
| Different Node.js or Python version | Use Node.js 20 and Python 3.12 locally, as CI does. |
| The code relies on a value from your `.env` | CI only has `DATABASE_URL` and `DJANGO_SECRET_KEY` (backend) and no env values for the frontend. Give settings a safe default, or skip the feature when the value is empty (as GA4 and Sentry do). |
| A job shows as "skipped" | Normal: nothing changed in that folder. |

More CI and deploy troubleshooting: [docs/GITHUB_ACTIONS_SETUP.md](docs/GITHUB_ACTIONS_SETUP.md).
