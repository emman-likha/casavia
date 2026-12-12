import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_listing_shows_articles_from_every_parent(admin_client, publish_guide, publish_article):
    publish_guide("In guides")
    publish_article("Under home")
    html = admin_client.get(reverse("articles:index")).content.decode()
    assert "In guides" in html
    assert "Under home" in html


@pytest.mark.django_db
def test_filters_by_category(admin_client, publish_guide):
    publish_guide("Rent deposits", category="renting")
    publish_guide("Buying checklist", category="buying")
    html = admin_client.get(reverse("articles:index"), {"category": "renting"}).content.decode()
    assert "Rent deposits" in html
    assert "Buying checklist" not in html


@pytest.mark.django_db
def test_shows_the_category_column(admin_client, publish_guide):
    publish_guide("Rent deposits", category="renting")
    html = admin_client.get(reverse("articles:index")).content.decode()
    assert "Renting" in html


@pytest.mark.django_db
def test_listing_with_no_articles_loads(admin_client):
    assert admin_client.get(reverse("articles:index")).status_code == 200


@pytest.mark.django_db
def test_anonymous_user_is_sent_to_login(client):
    response = client.get(reverse("articles:index"))
    assert response.status_code == 302
    assert "login" in response["Location"]
