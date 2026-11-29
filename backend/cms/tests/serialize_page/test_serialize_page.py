import pytest

from cms.serializers import serialize_page


@pytest.mark.django_db
def test_article_page_payload(publish_article, image):
    article = publish_article(
        "Buying abroad",
        intro="What to budget.",
        og_image=image,
        seo_title="Buying property abroad",
        search_description="A guide to buying abroad.",
        canonical_url="https://example.com/buying",
        noindex=True,
        body=[("quote", {"quote": "Location matters.", "attribution": ""})],
    )
    data = serialize_page(article)
    assert data["type"] == "article"
    assert data["title"] == "Buying abroad"
    assert data["path"] == "/buying-abroad"
    assert data["intro"] == "What to budget."
    assert data["hero_image"]["width"] <= 1600
    assert data["body"][0]["type"] == "quote"
    assert data["seo"]["title"] == "Buying property abroad"
    assert data["seo"]["description"] == "A guide to buying abroad."
    assert data["seo"]["canonical"] == "https://example.com/buying"
    assert data["seo"]["noindex"] is True
    assert data["seo"]["og_image"].startswith("http")


@pytest.mark.django_db
def test_seo_falls_back_to_title_and_defaults(publish_article):
    data = serialize_page(publish_article("Plain"))
    assert data["seo"] == {
        "title": "Plain",
        "description": "",
        "canonical": None,
        "noindex": False,
        "og_image": None,
    }
    assert data["hero_image"] is None


@pytest.mark.django_db
def test_home_page_payload(home_page):
    data = serialize_page(home_page)
    assert data["type"] == "home"
    assert data["path"] == "/"
    assert data["body"] == []
    assert data["seo"]["noindex"] is False
