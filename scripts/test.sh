#!/usr/bin/env bash
# Run the project's unit tests.
#
# Usage:
#   ./scripts/test.sh                    # backend + frontend
#   ./scripts/test.sh backend            # backend only
#   ./scripts/test.sh frontend           # frontend only
#   ./scripts/test.sh backend get_page   # only the tests in backend/*/tests/get_page/
#   ./scripts/test.sh frontend ChatWidget
#
# Backend tests run inside the Docker "backend" container when it is running,
# otherwise in the local .venv (or whatever python is on PATH).

set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET="${1:-all}"
NAME="${2:-}"
STATUS=0

case "$TARGET" in
  all|backend|frontend) ;;
  *) echo "Unknown target '$TARGET'. Use: all, backend or frontend." >&2; exit 2 ;;
esac

run_backend() {
  echo "==> Backend tests"
  cd "$ROOT/backend" || return 1

  local paths=()
  if [ -n "$NAME" ]; then
    for dir in */tests/"$NAME"; do
      [ -d "$dir" ] && paths+=("$dir")
    done
    if [ ${#paths[@]} -eq 0 ]; then
      echo "No backend test folder named '$NAME' (looked for backend/*/tests/$NAME/)." >&2
      return 1
    fi
  fi

  if docker compose ps --status running --services 2>/dev/null | grep -qx backend; then
    docker compose exec -T backend pytest "${paths[@]}"
    return $?
  fi

  local python="python"
  if [ -x "$ROOT/.venv/Scripts/python.exe" ]; then
    python="$ROOT/.venv/Scripts/python.exe"
  elif [ -x "$ROOT/.venv/bin/python" ]; then
    python="$ROOT/.venv/bin/python"
  fi

  if ! "$python" -c "import pytest, pytest_django" 2>/dev/null; then
    echo "pytest is not installed. Run: pip install -r backend/requirements.txt" >&2
    return 1
  fi

  # Django reads these from the environment; outside Docker nobody loads .env for us.
  if [ -z "${DJANGO_SECRET_KEY:-}" ] || [ -z "${DATABASE_URL:-}" ]; then
    echo "The backend container is not running, and DJANGO_SECRET_KEY / DATABASE_URL are not set." >&2
    echo "Start Docker first (docker compose up -d), or export both variables to test with your own database." >&2
    return 1
  fi

  "$python" -m pytest "${paths[@]}"
}

run_frontend() {
  echo "==> Frontend tests"
  cd "$ROOT/frontend" || return 1

  if [ ! -f package.json ] || ! grep -q '"test"' package.json; then
    echo "Skipped: no \"test\" script in frontend/package.json yet."
    return 0
  fi
  if [ ! -d node_modules ]; then
    echo "node_modules is missing. Run: cd frontend && npm install" >&2
    return 1
  fi

  npm test -- --run ${NAME:+"$NAME"}
}

if [ "$TARGET" = "all" ] || [ "$TARGET" = "backend" ]; then
  run_backend || STATUS=1
fi
if [ "$TARGET" = "all" ] || [ "$TARGET" = "frontend" ]; then
  run_frontend || STATUS=1
fi

if [ $STATUS -eq 0 ]; then echo "==> All tests passed"; else echo "==> Some tests failed" >&2; fi
exit $STATUS
