import json
import logging
from urllib.request import Request, urlopen

from celery import shared_task
from django.conf import settings

logger = logging.getLogger(__name__)

# Every frontend fetch of CMS data is cached under this tag (frontend/lib/cmsFetch).
CMS_CACHE_TAG = "cms"


@shared_task(autoretry_for=(OSError,), retry_backoff=True, max_retries=3)
def revalidate_frontend():
    """Tell Next.js that CMS content changed, so it refreshes its cached pages."""
    secret = settings.REVALIDATE_SECRET
    if not secret:
        logger.warning("REVALIDATE_SECRET is not set; the frontend will not refresh on publish.")
        return
    request = Request(
        f"{settings.FRONTEND_INTERNAL_URL.rstrip('/')}/api/revalidate",
        data=json.dumps({"tag": CMS_CACHE_TAG}).encode(),
        headers={"Content-Type": "application/json", "x-revalidate-secret": secret},
        method="POST",
    )
    # urlopen raises (HTTPError/URLError are OSErrors) on failure, so Celery retries.
    with urlopen(request, timeout=5):
        pass
