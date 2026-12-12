import pytest
from django.test import RequestFactory

from cms.models import ArticlePage
from cms.wagtail_hooks import ArticlePageFilterSet


def filtered(data, user):
    request = RequestFactory().get("/", data)
    request.user = user
    filterset = ArticlePageFilterSet(data=data, queryset=ArticlePage.objects.all(), request=request)
    assert filterset.is_valid(), filterset.errors
    return {page.title for page in filterset.qs}


@pytest.mark.django_db
def test_parent_keeps_only_that_folders_articles(admin_user, folder, publish_in_folder, publish_guide):
    publish_in_folder("Tip one")
    publish_guide("Guide one")
    assert filtered({"parent": folder.pk}, admin_user) == {"Tip one"}


@pytest.mark.django_db
def test_no_parent_keeps_every_article(admin_user, publish_in_folder, publish_guide):
    publish_in_folder("Tip one")
    publish_guide("Guide one")
    assert filtered({}, admin_user) == {"Tip one", "Guide one"}


@pytest.mark.django_db
def test_parent_and_category_combine(admin_user, guides_page, publish_guide):
    publish_guide("Rent deposits", category="renting")
    publish_guide("Buying checklist", category="buying")
    assert filtered({"parent": guides_page.pk, "category": "renting"}, admin_user) == {"Rent deposits"}


@pytest.mark.django_db
def test_page_that_is_not_a_listing_is_not_a_valid_folder(admin_user, home_page, guides_page):
    request = RequestFactory().get("/")
    request.user = admin_user
    filterset = ArticlePageFilterSet(
        data={"parent": home_page.pk}, queryset=ArticlePage.objects.all(), request=request
    )
    assert not filterset.is_valid()


@pytest.mark.django_db
def test_empty_listing_is_a_valid_folder(admin_user, guides_page):
    assert filtered({"parent": guides_page.pk}, admin_user) == set()
