import pytest

from cms.queries import find_listing


@pytest.mark.django_db
def test_finds_guides_by_path(guides_page):
    assert find_listing("/guides") == guides_page


@pytest.mark.django_db
def test_finds_any_listing_by_path(guides_page, folder):
    assert find_listing("/tips") == folder


@pytest.mark.django_db
def test_home_is_not_a_listing(home_page):
    assert find_listing("/") is None


@pytest.mark.django_db
def test_article_is_not_a_listing(publish_guide):
    publish_guide("Guide one", slug="guide-one")
    assert find_listing("/guides/guide-one") is None


@pytest.mark.django_db
def test_unknown_path_gives_none(guides_page):
    assert find_listing("/nope") is None


@pytest.mark.django_db
def test_unpublished_listing_gives_none(guides_page):
    guides_page.unpublish()
    assert find_listing("/guides") is None
