from unittest.mock import patch

import pytest

from cms.blocks import PAGE_BLOCKS
from cms.serializers import serialize_value

BLOCKS = dict(PAGE_BLOCKS)


def to_value(name, raw):
    return BLOCKS[name].to_python(raw)


def test_plain_struct_passes_values_through():
    value = to_value("quote", {"quote": "Location matters.", "attribution": "A buyer"})
    assert serialize_value(BLOCKS["quote"], value) == {"quote": "Location matters.", "attribution": "A buyer"}


@pytest.mark.django_db
def test_hero_serializes_image_and_links(image):
    raw = {
        "eyebrow": "Property, explained properly",
        "image": image.id,
        "headline": "Find a place to call home,",
        "headline_emphasis": "wherever the world takes you.",
        "value_proposition": "",
        "primary_cta": {"label": "Explore guides", "page": None, "url": "https://example.com/g"},
        "secondary_cta": {"label": "", "page": None, "url": ""},
    }
    data = serialize_value(BLOCKS["hero"], to_value("hero", raw))
    assert data["headline_emphasis"] == "wherever the world takes you."
    assert data["image"]["url"].startswith("http")
    assert data["primary_cta"] == {"label": "Explore guides", "href": "https://example.com/g", "external": True}
    assert data["secondary_cta"] is None


@pytest.mark.django_db
def test_page_chooser_list_becomes_cards(make_article):
    article = make_article("Renting")
    data = serialize_value(BLOCKS["related_guides"], to_value("related_guides", {"heading": "Related", "guides": [article.id]}))
    assert [card["path"] for card in data["guides"]] == ["/renting"]


@pytest.mark.django_db
def test_rich_text_expands_internal_links(make_article):
    article = make_article("Renting")
    source = f'<p><a linktype="page" id="{article.id}">Renting</a></p>'
    html = serialize_value(BLOCKS["rich_text"], to_value("rich_text", source))
    assert 'href="/renting/"' in html
    assert "linktype" not in html


@pytest.mark.django_db
def test_captioned_image_keeps_contextual_alt(image):
    raw = {"image": {"image": image.id, "alt_text": "A villa", "decorative": False}, "caption": "Sintra"}
    data = serialize_value(BLOCKS["image"], to_value("image", raw))
    assert data["image"]["alt"] == "A villa"
    assert data["caption"] == "Sintra"


@pytest.mark.django_db
def test_decorative_image_has_empty_alt(image):
    raw = {"image": {"image": image.id, "alt_text": "", "decorative": True}, "caption": ""}
    assert serialize_value(BLOCKS["image"], to_value("image", raw))["image"]["alt"] == ""


def test_video_uses_embed_serializer():
    with patch("cms.serializers.get_embed", side_effect=OSError):
        data = serialize_value(BLOCKS["video"], to_value("video", {"video": "https://youtu.be/x", "caption": ""}))
    assert data["video"]["url"] == "https://youtu.be/x"
