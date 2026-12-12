import json
from uuid import uuid4

from django.contrib.contenttypes.models import ContentType
from django.core.signing import TimestampSigner
from django.template.response import TemplateResponse
from django.utils.http import urlencode
from wagtail.models import Site
from wagtail_headless_preview.models import PagePreview, get_client_root_url_from_site

NAVIGATION_PREVIEW_SALT = "casavia.{}-preview"


def serve_navigation_preview(request, setting, data):
    """Store a temporary snapshot of validated, unsaved settings for the preview iframe."""
    navigator = setting._meta.model_name
    PagePreview.garbage_collect()
    token = TimestampSigner(salt=NAVIGATION_PREVIEW_SALT.format(navigator)).sign(uuid4().hex)
    PagePreview.objects.create(
        token=token,
        content_type=ContentType.objects.get_for_model(setting),
        content_json=json.dumps(data),
    )
    preview_root = get_client_root_url_from_site(Site.find_for_request(request)).rstrip("/")
    url = f"{preview_root}/{navigator}?{urlencode({'token': token})}"
    return TemplateResponse(
        request,
        "wagtail_headless_preview/preview.html",
        {"preview_url": url},
        headers={"Cache-Control": "no-store", "Referrer-Policy": "no-referrer"},
    )
