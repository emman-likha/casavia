#!/usr/bin/env bash
# Run the backend (Django/Wagtail + Celery worker) for local development.
#
# Usage:
#   ./scripts/backend.sh          # in Docker: db, redis, backend, worker (default)
#   ./scripts/backend.sh docker   # same as above
#   ./scripts/backend.sh local    # db + redis in Docker, Django + Celery from the local .venv
#
# Both modes run migrations first, then serve the backend on http://localhost:8000.
# Stop with Ctrl+C. In docker mode the containers keep running; stop them with `docker compose down`.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MODE="${1:-docker}"

case "$MODE" in
  docker|local) ;;
  *) echo "Unknown mode '$MODE'. Use: docker or local." >&2; exit 2 ;;
esac

cd "$ROOT"

if [ ! -f .env ]; then
  echo "No .env file. Create it with: cp .env.example .env (then replace every change-me value)." >&2
  exit 1
fi
if ! docker info >/dev/null 2>&1; then
  echo "Docker is not running. Start Docker Desktop first." >&2
  exit 1
fi

wait_for_db() {
  echo "==> Waiting for the database"
  for _ in $(seq 1 30); do
    if docker compose exec -T db sh -c 'pg_isready -U "$POSTGRES_USER" -d "$POSTGRES_DB"' >/dev/null 2>&1; then
      return 0
    fi
    sleep 1
  done
  echo "The database did not become ready in 30 seconds. Check: docker compose logs db" >&2
  exit 1
}

run_docker() {
  echo "==> Starting db, redis, backend and worker in Docker"
  docker compose up -d --build db redis backend worker
  wait_for_db

  echo "==> Running migrations"
  docker compose exec -T backend python manage.py migrate --noinput

  echo "==> Backend: http://localhost:8000/admin  (Ctrl+C stops the logs; containers keep running)"
  docker compose logs -f backend worker
}

# Read .env into the environment without evaluating it as shell code.
load_env() {
  local key value
  while IFS='=' read -r key value || [ -n "$key" ]; do
    key="${key%$'\r'}"
    value="${value%$'\r'}"
    case "$key" in ''|\#*) continue ;; esac
    value="${value%\"}"; value="${value#\"}"
    export "$key=$value"
  done < .env
}

run_local() {
  local python=""
  if [ -x "$ROOT/.venv/Scripts/python.exe" ]; then
    python="$ROOT/.venv/Scripts/python.exe"
  elif [ -x "$ROOT/.venv/bin/python" ]; then
    python="$ROOT/.venv/bin/python"
  else
    echo "No .venv found. Create it with: python -m venv .venv && .venv/Scripts/pip install -r backend/requirements.txt" >&2
    exit 1
  fi
  # Reinstall the dependencies only when requirements.txt changed since the last install.
  local stamp="$ROOT/.venv/.backend-requirements-installed"
  if [ ! -f "$stamp" ] || [ "$ROOT/backend/requirements.txt" -nt "$stamp" ]; then
    echo "==> Installing backend dependencies into .venv"
    "$python" -m pip install -q -r "$ROOT/backend/requirements.txt"
    touch "$stamp"
  fi

  # The Docker backend/worker would fight over port 8000 and the Celery queue.
  local running
  running="$(docker compose ps --status running --services 2>/dev/null | grep -xE 'backend|worker' || true)"
  if [ -n "$running" ]; then
    echo "The Docker backend is already running ($(echo $running)). Stop it first: docker compose stop backend worker" >&2
    exit 1
  fi

  echo "==> Starting db and redis in Docker"
  docker compose up -d db redis
  wait_for_db

  load_env
  # .env uses Docker service names; from this machine they are on localhost (see compose.yml ports).
  DATABASE_URL="${DATABASE_URL/@db:5432/@localhost:5433}"
  REDIS_URL="${REDIS_URL/\/\/redis:/\/\/localhost:}"
  FRONTEND_INTERNAL_URL="${FRONTEND_INTERNAL_URL/\/\/frontend:/\/\/localhost:}"
  export DATABASE_URL REDIS_URL FRONTEND_INTERNAL_URL

  cd "$ROOT/backend"

  echo "==> Running migrations"
  "$python" manage.py migrate --noinput

  echo "==> Starting the Celery worker"
  # --pool=solo: Celery's default pool does not work on Windows.
  "$python" -m celery -A config worker -l info --pool=solo &
  local worker_pid=$!
  trap 'kill "$worker_pid" 2>/dev/null || true' EXIT INT TERM

  echo "==> Backend: http://localhost:8000/admin  (Ctrl+C to stop)"
  "$python" manage.py runserver 0.0.0.0:8000
}

if [ "$MODE" = "docker" ]; then run_docker; else run_local; fi
