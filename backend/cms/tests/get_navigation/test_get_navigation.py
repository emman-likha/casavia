import pytest

from cms.models import Footer, Navbar


@pytest.mark.django_db
def test_public_navigation_uses_defaults_without_writing_settings(client):
    response = client.get("/api/cms/navigation")

    assert response.status_code == 200
    assert response.json()["navbar"]["sticky"] is False
    assert response.json()["navbar"]["links"][0] == {"label": "Guides", "href": "/guides"}
    assert response.json()["footer"]["topic_links"][0]["href"] == "/guides?category=buying"
    assert not Navbar.objects.exists() and not Footer.objects.exists()


@pytest.mark.django_db
def test_public_navigation_reads_saved_settings_with_explicitly_empty_links(client):
    Navbar.objects.create(brand="Casavia Global", sticky=True, links=[], primary_action=[])
    Footer.objects.create(email="hello@example.com", legal_links=[("link", {"label": "Privacy", "url": "/privacy"})])

    response = client.get("/api/cms/navigation")

    assert response.status_code == 200
    data = response.json()
    assert data["navbar"]["brand"] == "Casavia Global"
    assert data["navbar"]["sticky"] is True
    assert data["navbar"]["links"] == []
    assert data["navbar"]["primary_action"] is None
    assert data["footer"]["email"] == "hello@example.com"
    assert data["footer"]["legal_links"] == [{"label": "Privacy", "href": "/privacy"}]
