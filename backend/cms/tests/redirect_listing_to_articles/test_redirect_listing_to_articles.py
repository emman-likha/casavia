import pytest
from django.urls import reverse

from cms.models import ArticlePage, GuidesIndexPage
from cms.wagtail_hooks import article_list_url, redirect_listing_to_articles


def listing_form(title, slug):
    return {"title": title, "slug": slug, "intro": "", "body-count": "0", "canonical_url": "", "action-publish": "1"}


@pytest.mark.django_db
def test_publishing_a_new_folder_opens_its_articles(admin_client, home_page):
    url = reverse("wagtailadmin_pages:add", args=("cms", "guidesindexpage", home_page.pk))
    response = admin_client.post(url, listing_form("Tips", "tips"))
    tips = GuidesIndexPage.objects.get(slug="tips")
    assert response.status_code == 302
    assert response["Location"] == article_list_url(tips)


@pytest.mark.django_db
def test_publishing_an_edited_folder_opens_its_articles(admin_client, guides_page):
    url = reverse("wagtailadmin_pages:edit", args=(guides_page.pk,))
    response = admin_client.post(url, listing_form("Guides", "guides"))
    assert response.status_code == 302
    assert response["Location"] == article_list_url(guides_page)


@pytest.mark.django_db
def test_saving_a_folder_draft_keeps_wagtails_redirect(admin_client, guides_page):
    url = reverse("wagtailadmin_pages:edit", args=(guides_page.pk,))
    form = listing_form("Guides", "guides")
    del form["action-publish"]
    response = admin_client.post(url, form)
    assert response["Location"] != article_list_url(guides_page)


@pytest.mark.django_db
def test_publishing_an_article_keeps_wagtails_redirect(rf):
    assert redirect_listing_to_articles(rf.post("/"), ArticlePage()) is None
