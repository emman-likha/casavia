import json
import time
from unittest.mock import patch

import pytest
from django.contrib.contenttypes.models import ContentType
from django.core.signing import TimestampSigner
from wagtail_headless_preview.models import PagePreview

from cms.models import Footer, Navbar
from cms.navigation_previews import NAVIGATION_PREVIEW_SALT
from cms.queries import PREVIEW_MAX_AGE
from cms.serializers import serialize_footer, serialize_navbar


@pytest.mark.django_db
@pytest.mark.parametrize("model,other_model,data", [
    (Navbar, Footer, serialize_navbar(Navbar(brand="Preview only"))),
    (Footer, Navbar, serialize_footer(Footer(description="Preview only"))),
])
@pytest.mark.parametrize("scenario,status", [
    ("valid", 200), ("forged", 404), ("expired", 404), ("other model", 404), ("other navigator", 404),
])
def test_preview_accepts_only_fresh_tokens_for_the_requested_navigator(client, model, other_model, data, scenario, status):
    navigator = model._meta.model_name
    timestamp = time.time() - PREVIEW_MAX_AGE - 10 if scenario == "expired" else time.time()
    with patch("django.core.signing.time.time", return_value=timestamp):
        token = TimestampSigner(salt=NAVIGATION_PREVIEW_SALT.format(navigator)).sign("snapshot")

    PagePreview.objects.create(
        token=token,
        content_type=ContentType.objects.get_for_model(other_model if scenario == "other model" else model),
        content_json=json.dumps(data),
    )

    response = client.get("/api/cms/navigation/preview", {
        "navigator": other_model._meta.model_name if scenario == "other navigator" else navigator,
        "token": token + "tampered" if scenario == "forged" else token,
    })
    assert response.status_code == status
    if status == 200:
        assert response["Cache-Control"] == "no-store"
        assert response.json() == data
        assert client.get("/api/cms/navigation").json()[navigator] != data
