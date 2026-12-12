import pytest

from cms.models import ArticlePage, GuidesIndexPage
from home.models import HomePage


@pytest.mark.django_db
def test_publishes_under_home_with_intro_and_body(guides_page):
    assert guides_page.live
    assert guides_page.url_path.endswith("/guides/")
    assert guides_page.intro == "Practical, independent advice."
    assert len(guides_page.body) == 0


def test_only_lives_under_home_and_only_holds_articles():
    assert GuidesIndexPage.allowed_parent_page_models() == [HomePage]
    assert GuidesIndexPage.allowed_subpage_models() == [ArticlePage]


@pytest.mark.django_db
def test_a_site_can_have_several(guides_page, home_page):
    assert GuidesIndexPage.can_create_at(home_page)


def test_is_called_article_listing_in_the_admin():
    assert GuidesIndexPage.get_verbose_name() == "Article listing"


@pytest.mark.django_db
def test_can_be_created_when_none_exists(home_page):
    assert GuidesIndexPage.can_create_at(home_page)
