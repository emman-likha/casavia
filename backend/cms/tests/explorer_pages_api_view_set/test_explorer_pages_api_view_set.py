import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_regular_admin_api_still_includes_hidden_listing(admin_client, home_page, guides_page):
    response = admin_client.get(reverse("wagtailadmin_api:pages:listing"), {"child_of": home_page.pk})

    assert response.status_code == 200
    assert guides_page.pk in {item["id"] for item in response.json()["items"]}
