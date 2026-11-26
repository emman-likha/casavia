up:        ; docker compose up --build
down:      ; docker compose down
migrate:   ; docker compose exec backend python manage.py migrate
superuser: ; docker compose exec backend python manage.py createsuperuser
test:      ; docker compose exec backend pytest
logs:      ; docker compose logs -f
