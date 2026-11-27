# Casavia

An SEO-focused website with its own CMS, a RAG chatbot and Google Analytics 4. It is one repo (Next.js frontend + Django/Wagtail backend), runs locally in Docker Compose, and deploys through GitHub Actions.

- Full tool list: [docs/setup/TECH_STACK.md](docs/setup/TECH_STACK.md)
- Full setup and deploy guide: [docs/setup/Step-by-Step Guide Next.js + Wagtail SEO Site with RAG Chatbot.md](docs/setup/Step-by-Step%20Guide%20Next.js%20+%20Wagtail%20SEO%20Site%20with%20RAG%20Chatbot.md)
- GitHub Actions variables, secrets and server setup: [docs/GITHUB_ACTIONS_SETUP.md](docs/GITHUB_ACTIONS_SETUP.md)

## Tech stack

| Layer | Tools |
| --- | --- |
| Frontend | Next.js (App Router), React, TypeScript, Tailwind CSS |
| CMS + API | Django, Wagtail, Django Ninja |
| Database | PostgreSQL 16 + pgvector |
| Background jobs | Celery + Redis |
| RAG chatbot | LlamaIndex, sentence-transformers, Cloudflare Workers AI |
| Analytics | Google Analytics 4 |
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
| `make migrate` | Run Django migrations |
| `make superuser` | Create a Wagtail admin user |
| `make test` | Run backend tests in the Docker container |
| `make logs` | Follow the logs of all services |

## Testing

Every new component or function gets its own folder with its unit tests (see [AGENTS.md](AGENTS.md)):

- Backend: `backend/<app>/tests/<name>/test_<name>.py`
- Frontend: `frontend/src/components/<Name>/<Name>.test.tsx` or `frontend/src/lib/<name>/<name>.test.ts`

Run the tests with `scripts/test.sh` (on Windows, use Git Bash):

```bash
./scripts/test.sh                      # backend + frontend
./scripts/test.sh backend              # backend only
./scripts/test.sh frontend             # frontend only
./scripts/test.sh backend get_page     # only backend/*/tests/get_page/
./scripts/test.sh frontend ChatWidget  # only tests matching ChatWidget
```

- Backend tests run inside the Docker `backend` container when it is running, otherwise in the local `.venv`. To run them without Docker, install the dependencies first: `pip install -r backend/requirements.txt`.
- Frontend tests are skipped until Vitest is set up in `frontend/package.json`.
- The script exits with a non-zero code when any test fails.

Run the tests before pushing, since CI runs the same checks.
