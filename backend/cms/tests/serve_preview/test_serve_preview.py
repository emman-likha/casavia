from urllib.parse import parse_qs, urlsplit

import pytest
from django.urls import reverse

from cms.models import Footer, Navbar


@pytest.mark.django_db
def test_navbar_editor_previews_unsaved_form_values(admin_client):
    navbar = Navbar.load()
    args = ("cms", "navbar", navbar.pk)
    editor = admin_client.get(reverse("wagtailsettings:edit", args=args))
    preview_url = reverse("wagtailsettings:preview_on_edit", args=args)
    assert editor.status_code == 200
    assert preview_url in editor.content.decode()
    assert 'name="sticky"' in editor.content.decode()

    response = admin_client.post(preview_url, {
        "brand": "Draft Casavia",
        "sticky": "on",
        "locale_label": "English",
        "links-count": 0,
        "primary_action-count": 0,
        "locale_links-count": 0,
    })
    assert response.json()["is_valid"] is True

    response = admin_client.get(preview_url, {"in_preview_panel": "true"})
    assert response.status_code == 200
    assert "no-store" in response["Cache-Control"].split(", ")
    assert "data-site-preview" in response.rendered_content
    assert 'referrerpolicy="origin"' in response.rendered_content
    url = urlsplit(response.context_data["preview_url"])
    assert url.path == "/cms-preview/navbar"

    token = parse_qs(url.query)["token"][0]
    draft = admin_client.get("/api/cms/navigation/preview", {"token": token}).json()
    assert draft["brand"] == "Draft Casavia"
    assert draft["sticky"] is True
    assert draft["links"] == []
    navbar.refresh_from_db()
    assert navbar.brand == "Casavia"
    assert navbar.sticky is False
    assert navbar.links


@pytest.mark.django_db
def test_footer_editor_previews_unsaved_form_values(admin_client):
    footer = Footer.load()
    args = ("cms", "footer", footer.pk)
    editor = admin_client.get(reverse("wagtailsettings:edit", args=args))
    preview_url = reverse("wagtailsettings:preview_on_edit", args=args)

    assert editor.status_code == 200
    assert preview_url in editor.content.decode()
    posted = admin_client.post(preview_url, {
        "description": "Draft footer description",
        "email": "preview@example.com",
        "address": "Draft office address",
        "explore_links-count": 0,
        "topic_links-count": 0,
        "social_links-count": 0,
        "legal_links-count": 0,
    })
    assert posted.json()["is_valid"] is True

    response = admin_client.get(preview_url, {"in_preview_panel": "true"})
    assert response.status_code == 200
    assert "no-store" in response["Cache-Control"].split(", ")
    url = urlsplit(response.context_data["preview_url"])
    assert url.path == "/cms-preview/footer"

    token = parse_qs(url.query)["token"][0]
    draft = admin_client.get("/api/cms/navigation/preview", {"navigator": "footer", "token": token})
    assert draft.status_code == 200
    assert draft.json()["description"] == "Draft footer description"
    assert draft.json()["email"] == "preview@example.com"
    assert draft.json()["explore_links"] == []

    footer.refresh_from_db()
    assert footer.email == ""
    assert footer.explore_links


@pytest.mark.django_db
@pytest.mark.parametrize("model", [Navbar, Footer])
def test_navigation_preview_requires_editor_access(client, model):
    setting = model.load()
    url = reverse("wagtailsettings:preview_on_edit", args=("cms", model._meta.model_name, setting.pk))

    assert client.get(url).status_code == 302
