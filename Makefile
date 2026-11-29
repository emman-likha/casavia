# Run scripts/test.sh with Git Bash on Windows. Plain `bash` there is often WSL's bash,
# which runs in a different environment. Override with: make test BASH="path/to/bash.exe"
ifeq ($(OS),Windows_NT)
BASH ?= "C:/Program Files/Git/bin/bash.exe"
else
BASH ?= bash
endif

.PHONY: up down migrate superuser test test-backend test-frontend logs

up:        ; docker compose up --build
down:      ; docker compose down
migrate:   ; docker compose exec backend python manage.py migrate
superuser: ; docker compose exec backend python manage.py createsuperuser
logs:      ; docker compose logs -f

# Backend + frontend. Optional NAME= runs one test folder, e.g. make test-backend NAME=get_page
test:          ; $(BASH) scripts/test.sh all $(NAME)
test-backend:  ; $(BASH) scripts/test.sh backend $(NAME)
test-frontend: ; $(BASH) scripts/test.sh frontend $(NAME)
