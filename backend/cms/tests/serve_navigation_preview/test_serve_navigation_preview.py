from urllib.parse import parse_qs, urlsplit

import pytest
from django.contrib.contenttypes.models import ContentType
from django.core.signing import TimestampSigner
from wagtail_headless_preview.models import PagePreview

from cms.models import Footer, Navbar
from cms.navigation_previews import NAVIGATION_PREVIEW_SALT, serve_navigation_preview


@pytest.mark.django_db
@pytest.mark.parametrize("model", [Navbar, Footer])
def test_preview_snapshot_uses_component_specific_token_and_path(rf, model):
    navigator = model._meta.model_name
    response = serve_navigation_preview(rf.get("/admin/"), model(), {})
    url = urlsplit(response.context_data["preview_url"])
    token = parse_qs(url.query)["token"][0]

    assert url.path == f"/cms-preview/{navigator}"
    assert TimestampSigner(salt=NAVIGATION_PREVIEW_SALT.format(navigator)).unsign(token)
    assert PagePreview.objects.get(token=token).content_type == ContentType.objects.get_for_model(model)
    assert response["Referrer-Policy"] == "no-referrer"


@pytest.mark.django_db
def test_new_preview_does_not_replace_another_draft(rf):
    for data in [{"description": "First edit"}, {"description": "Second edit"}]:
        serve_navigation_preview(rf.get("/admin/"), Footer(), data)

    assert set(PagePreview.objects.values_list("content_json", flat=True)) == {
        '{"description": "First edit"}', '{"description": "Second edit"}',
    }
