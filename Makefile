# Run scripts/test.sh with Git Bash on Windows. Plain `bash` there is often WSL's bash,
# which runs in a different environment. Override with: make test BASH="path/to/bash.exe"
ifeq ($(OS),Windows_NT)
BASH ?= "C:/Program Files/Git/bin/bash.exe"
BACKEND_PYTHON ?= $(or $(firstword $(wildcard venv/Scripts/python.exe .venv/Scripts/python.exe)),python)
else
BASH ?= bash
BACKEND_PYTHON ?= $(or $(firstword $(wildcard venv/bin/python .venv/bin/python)),python)
endif

.PHONY: up down migrate superuser test test-backend test-frontend logs recreate backend backend-local backend-cli

up:        ; docker compose up --build
down:      ; docker compose down
migrate:   ; docker compose exec backend python manage.py migrate
superuser: ; docker compose exec backend python manage.py createsuperuser
logs:      ; docker compose logs -f

# Backend only (db, redis, Django, Celery), with migrations. See scripts/backend.sh.
backend:       ; $(BASH) scripts/backend.sh docker
backend-local: ; $(BASH) scripts/backend.sh local

# Run just Django with the database and Redis settings from the current shell.
backend-cli:   ; "$(BACKEND_PYTHON)" backend/manage.py runserver

# Rebuild and recreate every service except the database. db is only started if stopped,
# and the pgdata/media volumes are kept, so Wagtail content and uploads survive.
recreate:  ; docker compose up -d db && docker compose up --build --force-recreate --no-deps redis backend worker frontend

# Backend + frontend. Optional NAME= runs one test folder, e.g. make test-backend NAME=get_page
test:          ; $(BASH) scripts/test.sh all $(NAME)
test-backend:  ; $(BASH) scripts/test.sh backend $(NAME)
test-frontend: ; $(BASH) scripts/test.sh frontend $(NAME)
