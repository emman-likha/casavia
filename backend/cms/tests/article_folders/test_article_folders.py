import pytest
from django.contrib.auth import get_user_model

from cms.wagtail_hooks import article_folders


@pytest.mark.django_db
def test_lists_every_listing_with_its_article_count(publish_guide, publish_in_folder):
    publish_guide("Guide one")
    publish_guide("Guide two")
    publish_in_folder("Tip one")
    assert {page.title: page.article_count for page in article_folders()} == {"Guides": 2, "Tips": 1}


@pytest.mark.django_db
def test_includes_empty_listings(guides_page):
    assert [(page.title, page.article_count) for page in article_folders()] == [("Guides", 0)]


@pytest.mark.django_db
def test_other_pages_are_not_folders(home_page, publish_article):
    publish_article("Loose article under home")  # created in code; the admin no longer allows it
    assert list(article_folders()) == []


@pytest.mark.django_db
def test_sorted_by_title(guides_page, folder):
    assert [page.title for page in article_folders()] == ["Guides", "Tips"]


@pytest.mark.django_db
def test_user_without_page_permissions_sees_no_folders(guides_page):
    user = get_user_model().objects.create_user("nobody", password="x")
    assert list(article_folders(user)) == []
