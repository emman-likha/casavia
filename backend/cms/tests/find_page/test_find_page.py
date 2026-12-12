import pytest

from cms.models import ArticlePage
from cms.queries import find_page
from home.models import HomePage


@pytest.mark.django_db
def test_root_path_is_home(home_page):
    page = find_page("/")
    assert isinstance(page, HomePage)
    assert page.id == home_page.id


@pytest.mark.django_db
@pytest.mark.parametrize("path", ["/renting", "renting", "/renting/", "renting/"])
def test_slashes_are_optional(publish_article, path):
    article = publish_article("Renting")
    page = find_page(path)
    assert isinstance(page, ArticlePage)
    assert page.id == article.id


@pytest.mark.django_db
def test_nested_path(publish_article):
    parent = publish_article("Guides")
    child = ArticlePage(title="Lisbon")
    parent.add_child(instance=child)
    child.save_revision().publish()
    assert find_page("/guides/lisbon").id == child.id


@pytest.mark.django_db
def test_unknown_path_is_none():
    assert find_page("/does-not-exist") is None


@pytest.mark.django_db
def test_unpublished_page_is_none(publish_article):
    publish_article("Draft").unpublish()
    assert find_page("/draft") is None


@pytest.mark.django_db
def test_folder_path_is_its_listing_page(folder):
    assert find_page("/tips") == folder


@pytest.mark.django_db
def test_article_in_folder_is_found(publish_in_folder):
    publish_in_folder("Tip one", slug="tip-one")
    assert find_page("/tips/tip-one").title == "Tip one"
