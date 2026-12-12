import pytest
from django.urls import reverse
from wagtail.models import Page


@pytest.fixture
def about_page(home_page):
    about = Page(title="About us", slug="about")
    home_page.add_child(instance=about)
    return about


@pytest.mark.django_db
def test_pages_tree_hides_listings_but_keeps_other_pages(admin_client, home_page, guides_page, about_page):
    html = admin_client.get(reverse("wagtailadmin_explore", args=(home_page.pk,))).content.decode()
    assert "About us" in html
    assert reverse("wagtailadmin_pages:edit", args=(guides_page.pk,)) not in html


@pytest.mark.django_db
def test_sidebar_explorer_api_hides_listings(admin_client, home_page, guides_page, about_page):
    response = admin_client.get(
        "/admin/api/main/pages/", {"child_of": home_page.pk, "for_explorer": 1, "fields": "title"}
    )
    titles = [item["title"] for item in response.json()["items"]]
    assert "About us" in titles
    assert "Guides" not in titles


@pytest.mark.django_db
def test_exploring_inside_a_listing_still_shows_its_articles(admin_client, guides_page, publish_guide):
    publish_guide("Guide one")
    html = admin_client.get(reverse("wagtailadmin_explore", args=(guides_page.pk,))).content.decode()
    assert "Guide one" in html
