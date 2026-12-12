import pytest

from cms.serializers import serialize_page_card


@pytest.mark.django_db
def test_article_card(publish_article, image):
    article = publish_article("Lisbon neighbourhoods", intro="Where to live.", og_image=image)
    card = serialize_page_card(article)
    assert card["id"] == article.id
    assert card["type"] == "article"
    assert card["title"] == "Lisbon neighbourhoods"
    assert card["path"] == "/lisbon-neighbourhoods"
    assert card["intro"] == "Where to live."
    assert card["image"]["url"].endswith(".png")
    assert card["updated"] == article.last_published_at.isoformat()


@pytest.mark.django_db
def test_card_without_image_or_publish_date(make_article):
    card = serialize_page_card(make_article())
    assert card["image"] is None
    assert card["updated"] is None


@pytest.mark.django_db
def test_home_card_has_empty_intro(home_page):
    assert serialize_page_card(home_page)["intro"] == ""


def test_none_page_is_none():
    assert serialize_page_card(None) is None


@pytest.mark.django_db
def test_card_has_category_and_prefers_the_hero_image(publish_guide, image):
    card = serialize_page_card(publish_guide("Mortgage basics", category="buying", hero_image=image))
    assert card["category"] == {"value": "buying", "label": "Buying"}
    assert card["image"]["url"].endswith(".png")
    assert card["path"] == "/guides/mortgage-basics"


@pytest.mark.django_db
def test_card_without_category(make_article, home_page):
    assert serialize_page_card(make_article())["category"] is None
    assert serialize_page_card(home_page)["category"] is None
