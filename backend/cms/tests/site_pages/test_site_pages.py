import pytest
from wagtail.models import Page

from cms.queries import site_pages


@pytest.mark.django_db
def test_includes_home_and_live_articles(home_page, publish_article):
    article = publish_article("Shown")
    ids = set(site_pages().values_list("id", flat=True))
    assert {home_page.id, article.id} <= ids


@pytest.mark.django_db
def test_excludes_unpublished_pages(publish_article):
    hidden = publish_article("Hidden")
    hidden.unpublish()
    assert hidden.id not in site_pages().values_list("id", flat=True)


@pytest.mark.django_db
def test_excludes_the_tree_root():
    root = Page.get_first_root_node()
    assert root.id not in site_pages().values_list("id", flat=True)
