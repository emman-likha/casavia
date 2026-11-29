import pytest

from cms.serializers import page_path


@pytest.mark.django_db
def test_home_page_path_is_root(home_page):
    assert page_path(home_page) == "/"


@pytest.mark.django_db
def test_article_path_has_no_trailing_slash(make_article):
    article = make_article("Renting in Singapore")
    assert page_path(article) == "/renting-in-singapore"


@pytest.mark.django_db
def test_nested_page_path(make_article):
    parent = make_article("Guides")
    child = parent.add_child(instance=type(parent)(title="Lisbon"))
    assert page_path(child) == "/guides/lisbon"


def test_none_page_has_no_path():
    assert page_path(None) is None
