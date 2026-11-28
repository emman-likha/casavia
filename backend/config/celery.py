import os

from celery import Celery

# The worker loads Django settings like manage.py does; .env sets the real module.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings.dev")

app = Celery("config")
# Read every setting that starts with CELERY_ from Django settings (e.g. CELERY_BROKER_URL).
app.config_from_object("django.conf:settings", namespace="CELERY")
# Find tasks.py in every installed app.
app.autodiscover_tasks()
