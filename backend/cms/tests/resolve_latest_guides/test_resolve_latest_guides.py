import pytest

from cms.serializers import resolve_latest_guides


@pytest.mark.django_db
def test_newest_first_limited_to_count(publish_article):
    titles = ["Old", "Middle", "New"]
    for title in titles:
        publish_article(title)
    assert [card["title"] for card in resolve_latest_guides(2)] == ["New", "Middle"]


@pytest.mark.django_db
def test_excludes_given_ids(publish_article):
    first = publish_article("First")
    publish_article("Second")
    assert [card["title"] for card in resolve_latest_guides(5, exclude_ids=[first.id])] == ["Second"]


@pytest.mark.django_db
def test_skips_unpublished_articles(publish_article):
    hidden = publish_article("Hidden")
    hidden.unpublish()
    publish_article("Shown")
    assert [card["title"] for card in resolve_latest_guides(5)] == ["Shown"]


@pytest.mark.django_db
def test_no_articles_gives_empty_list():
    assert resolve_latest_guides(6) == []


@pytest.mark.django_db
def test_parent_limits_to_its_children(guides_page, publish_guide, publish_article):
    publish_guide("In guides")
    publish_article("Under home")
    assert [card["title"] for card in resolve_latest_guides(5, parent=guides_page)] == ["In guides"]
