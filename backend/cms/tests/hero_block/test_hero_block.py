import pytest
from wagtail.blocks import StructBlockValidationError

from cms.blocks import HeroBlock
from cms.tests.conftest import clean_block


def raw_hero(image, url_link, empty_link, **overrides):
    raw = {
        "eyebrow": "",
        "image": image.id,
        "headline": "Find a place to call home,",
        "headline_emphasis": "",
        "value_proposition": "",
        "primary_cta": url_link,
        "secondary_cta": empty_link,
    }
    raw.update(overrides)
    return raw


@pytest.mark.django_db
def test_minimal_hero_is_valid(image, url_link, empty_link):
    value = clean_block(HeroBlock(), raw_hero(image, url_link, empty_link))
    assert value["headline"] == "Find a place to call home,"
    assert value["primary_cta"]["url"] == "https://example.com/guides"


@pytest.mark.django_db
def test_hero_with_eyebrow_and_emphasis_is_valid(image, url_link, empty_link):
    raw = raw_hero(
        image,
        url_link,
        empty_link,
        eyebrow="Property, explained properly",
        headline_emphasis="wherever the world takes you.",
    )
    value = clean_block(HeroBlock(), raw)
    assert value["eyebrow"] == "Property, explained properly"
    assert value["headline_emphasis"] == "wherever the world takes you."


@pytest.mark.django_db
def test_headline_over_120_chars_is_invalid(image, url_link, empty_link):
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(HeroBlock(), raw_hero(image, url_link, empty_link, headline="x" * 121))
    assert "headline" in exc.value.block_errors


@pytest.mark.django_db
def test_headline_emphasis_over_80_chars_is_invalid(image, url_link, empty_link):
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(HeroBlock(), raw_hero(image, url_link, empty_link, headline_emphasis="x" * 81))
    assert "headline_emphasis" in exc.value.block_errors


@pytest.mark.django_db
def test_primary_cta_without_target_is_invalid(image, url_link, empty_link):
    no_target = {"label": "Explore guides", "page": None, "url": ""}
    with pytest.raises(StructBlockValidationError) as exc:
        clean_block(HeroBlock(), raw_hero(image, url_link, empty_link, primary_cta=no_target))
    assert "primary_cta" in exc.value.block_errors
