import pytest
from django.urls import reverse
from wagtail.models import Page

from cms.wagtail_hooks import article_list_url


@pytest.fixture
def about_page(home_page):
    about = Page(title="About us", slug="about")
    home_page.add_child(instance=about)
    return about


@pytest.mark.django_db
def test_pages_tree_shows_plain_pages_and_hides_listings(admin_client, home_page, guides_page, about_page):
    response = admin_client.get(reverse("wagtailadmin_explore", args=(home_page.pk,)))
    assert response.status_code == 200
    html = response.content.decode()
    assert "About us" in html
    assert reverse("wagtailadmin_pages:edit", args=(guides_page.pk,)) not in html


@pytest.mark.django_db
def test_sidebar_shows_plain_pages_and_hides_listings_and_articles(
    admin_client, home_page, guides_page, about_page, publish_guide
):
    publish_guide("Guide one")
    home_response = admin_client.get(
        "/admin/api/main/pages/", {"child_of": home_page.pk, "for_explorer": 1, "fields": "title"}
    )
    assert home_response.status_code == 200
    home_titles = {item["title"] for item in home_response.json()["items"]}
    assert about_page.title in home_titles
    assert guides_page.title not in home_titles

    guides_response = admin_client.get(
        "/admin/api/main/pages/", {"child_of": guides_page.pk, "for_explorer": 1, "fields": "title"}
    )
    assert guides_response.status_code == 200
    assert guides_response.json()["items"] == []


@pytest.mark.django_db
def test_article_stays_under_its_parent_and_is_managed_in_articles(admin_client, guides_page, publish_guide):
    article = publish_guide("Guide one")
    edit_url = reverse("wagtailadmin_pages:edit", args=(article.pk,))

    explorer_response = admin_client.get(reverse("wagtailadmin_explore", args=(guides_page.pk,)))
    assert explorer_response.status_code == 200
    assert edit_url not in explorer_response.content.decode()

    articles_response = admin_client.get(article_list_url(guides_page))
    assert articles_response.status_code == 200
    assert edit_url in articles_response.content.decode()
    assert reverse("wagtailadmin_pages:edit", args=(guides_page.pk,)) in articles_response.content.decode()

    article.refresh_from_db()
    assert article.get_parent().pk == guides_page.pk
    assert article.url_path == f"{guides_page.url_path}{article.slug}/"
